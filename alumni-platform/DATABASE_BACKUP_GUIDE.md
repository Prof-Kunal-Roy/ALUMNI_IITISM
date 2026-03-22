# 🗄️ Database Backup & Recovery Guide

## Local Development (SQLite)

### Backup SQLite Database
```bash
# Simple copy
cp db.sqlite3 backup_$(date +%Y%m%d_%H%M%S).sqlite3

# Or use Django
python manage.py dumpdata > backup_$(date +%Y%m%d_%H%M%S).json
```

### Restore SQLite Database
```bash
# From JSON dump
python manage.py loaddata backup_20240322_100000.json

# Or restore from copy
cp backup_20240322_100000.sqlite3 db.sqlite3
```

---

## Production (PostgreSQL on Render)

### Automated Backups

Render automatically backs up PostgreSQL databases:
- **Frequency**: Daily
- **Retention**: 14 days
- **Location**: Render servers (geographic redundancy)

### Manual Backup

#### 1. Export Database

```bash
# Using pg_dump
pg_dump $DATABASE_URL > backup_$(date +%Y%m%d_%H%M%S).sql

# Or from Render dashboard:
# 1. Go to Database service
# 2. Click "Connect"
# 3. Use provided connection command
```

#### 2. Backup to Cloud Storage (AWS S3)

```bash
# Install AWS CLI
pip install awscli

# Configure AWS credentials
aws configure

# Backup to S3
pg_dump $DATABASE_URL | gzip | \
  aws s3 cp - s3://your-bucket/backups/backup_$(date +%Y%m%d).sql.gz

# Automate with cron
0 2 * * * pg_dump $DATABASE_URL | gzip | \
  aws s3 cp - s3://your-bucket/backups/backup_$(date +\%Y\%m\%d).sql.gz
```

---

## Django Fixtures (Data Export)

### Export All Data
```bash
python manage.py dumpdata > full_backup.json
```

### Export Specific App
```bash
python manage.py dumpdata apps.users > users_backup.json
python manage.py dumpdata apps.mentorship > mentorship_backup.json
python manage.py dumpdata apps.messages > messages_backup.json
```

### Export Specific Model
```bash
python manage.py dumpdata apps.users.UserProfile > profiles_backup.json
python manage.py dumpdata apps.mentorship.MentorshipProgram > programs_backup.json
```

### Pretty-print JSON
```bash
python manage.py dumpdata --indent 2 > full_backup.json
```

---

## Restore from Fixtures

### Load All Data
```bash
python manage.py loaddata full_backup.json
```

### Load Specific Fixture
```bash
python manage.py loaddata users_backup.json
```

### Load in Specific Order
```bash
# Create fixtures first (without relationships)
python manage.py loaddata users_backup.json

# Then load related data
python manage.py loaddata mentorship_backup.json
python manage.py loaddata messages_backup.json
```

---

## Database Cloning

### Clone Production Database to Local

```bash
# 1. Get production database connection
# From Render: Database → Connect → copy connection string

# 2. Dump production database
pg_dump postgresql://user:password@host:5432/database > prod_backup.sql

# 3. Create local database
createdb alumni_local

# 4. Restore to local
psql alumni_local < prod_backup.sql
```

---

## Backup Strategies

### Daily Backup Script

Create `backup.sh`:

```bash
#!/bin/bash

# Configuration
BACKUP_DIR="/backups/alumni-platform"
DATABASE_URL=$1
RETENTION_DAYS=30
DATE=$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p $BACKUP_DIR

# Backup database
pg_dump $DATABASE_URL | gzip > $BACKUP_DIR/backup_$DATE.sql.gz

# Backup Django data
python manage.py dumpdata | gzip > $BACKUP_DIR/django_$DATE.json.gz

# Upload to S3
aws s3 cp $BACKUP_DIR/backup_$DATE.sql.gz s3://your-bucket/backups/

# Remove old backups (keep 30 days)
find $BACKUP_DIR -name "backup_*.sql.gz" -mtime +$RETENTION_DAYS -delete

echo "Backup completed: $DATE"
```

### Cron Job Schedule

```bash
# Edit crontab
crontab -e

# Add daily backup at 2 AM
0 2 * * * /path/to/backup.sh $DATABASE_URL >> /var/log/backup.log 2>&1

# Add weekly verification at 3 AM every Sunday
0 3 * * 0 /path/to/verify_backup.sh >> /var/log/backup.log 2>&1
```

---

## Database Monitoring

### Check Database Size

**PostgreSQL**:
```sql
SELECT 
  schemaname, 
  tablename, 
  pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

**SQLite**:
```bash
ls -lh db.sqlite3
```

### Monitor Backup Size

```bash
# Check S3 backup sizes
aws s3 ls s3://your-bucket/backups/ --summarize --human-readable
```

### Database Connection Check

```bash
# Test PostgreSQL connection
psql postgresql://user:password@host:5432/database -c "SELECT version();"
```

---

## Recovery Procedures

### Scenario 1: Accidental Data Deletion

**Steps**:
1. Take database offline (maintenance mode)
2. Restore from most recent backup
3. Verify data integrity
4. Take application back online
5. Notify users if needed

```bash
# Restore from backup
pg_restore -d alumni_platform backup_20240322.sql.gz

# Verify
python manage.py check
```

### Scenario 2: Database Corruption

**Steps**:
1. Identify corrupt tables
2. Restore from backup BEFORE corruption
3. Re-apply transactions manually if needed
4. Rebuild indexes
5. Run integrity checks

```bash
# Rebuild indexes
python manage.py dbshell
REINDEX DATABASE alumni_platform;

# Or from command line
reindexdb -U postgres alumni_platform
```

### Scenario 3: Disk Space Full

**Steps**:
1. Delete old backups
2. Vacuum database
3. Remove logs
4. Expand disk if needed

```bash
# Vacuum PostgreSQL
python manage.py dbshell
VACUUM FULL;

# Clean old logs
find /var/log -name "*.log" -mtime +30 -delete
```

---

## Backup Testing

### Monthly Restore Test

```bash
#!/bin/bash
# verify_backup.sh

echo "Testing backup restoration..."

# Create temporary database
createdb test_restore

# Restore from latest backup
LATEST_BACKUP=$(ls -t /backups/alumni-platform/*.sql.gz | head -1)
pg_restore -d test_restore $LATEST_BACKUP

# Run checks
python manage.py check
python manage.py migrate --check

# Count records
psql test_restore -c "SELECT COUNT(*) FROM users;"

# Clean up
dropdb test_restore

echo "Backup test completed successfully!"
```

---

## Disaster Recovery Plan

### RTO & RPO Targets

- **RTO (Recovery Time Objective)**: 1 hour
- **RPO (Recovery Point Objective)**: 1 day (daily backups)

### Steps for Full System Recovery

1. **Restore Database** (15 minutes)
   ```bash
   pg_restore -d alumni_platform latest_backup.sql.gz
   ```

2. **Verify Database** (10 minutes)
   ```bash
   python manage.py check
   python manage.py migrate --check
   ```

3. **Restore Static Files** (5 minutes)
   ```bash
   aws s3 sync s3://your-bucket/static ./staticfiles
   ```

4. **Restart Application** (5 minutes)
   ```bash
   gunicorn config.wsgi:application --reload
   ```

5. **Run Health Checks** (10 minutes)
   ```bash
   curl https://api.yourdomain.com/api/health/
   ```

6. **Notify Users** (if needed)
   - Email notification
   - Status page update
   - Social media announcement

---

## Backup Checklist

### Daily
- ✅ Automated backup runs
- ✅ Backup size reasonable
- ✅ No error messages in logs

### Weekly
- ✅ Review backup logs
- ✅ Verify S3 uploads
- ✅ Check storage usage

### Monthly
- ✅ Test backup restoration
- ✅ Verify data integrity
- ✅ Update recovery documentation

### Quarterly
- ✅ Full disaster recovery test
- ✅ Update backup scripts
- ✅ Review backup retention policy

---

## Common Issues

### Issue: Backup File Corrupted
```bash
# Verify backup integrity
gunzip -t backup_20240322.sql.gz

# Use previous backup
pg_restore -d alumni_platform backup_20240321.sql.gz
```

### Issue: Restore Fails Due to Constraints
```bash
# Restore without constraints first
pg_restore --disable-triggers -d alumni_platform backup.sql.gz

# Then re-enable
python manage.py migrate
```

### Issue: Out of Memory During Restore
```bash
# Use smaller chunks
pg_restore -d alumni_platform -j 1 backup.sql.gz

# Or restore single table
pg_restore -d alumni_platform -t table_name backup.sql.gz
```

---

## Security Considerations

### Backup Security

1. ✅ **Encrypt backups**
   ```bash
   gpg --encrypt backup.sql.gz
   ```

2. ✅ **Secure storage**
   - Use S3 bucket encryption
   - Enable versioning
   - Restrict access permissions

3. ✅ **Audit access**
   - Log all backup/restore operations
   - Monitor S3 access logs
   - Alert on unusual activity

4. ✅ **Retention policy**
   - Keep 30 days online
   - Archive to Glacier after 30 days
   - Delete after 1 year

---

## Tools & Services

### Recommended Backup Tools

1. **pg_dump** (Built-in)
2. **WAL-G** (Continuous backup)
3. **Barman** (Advanced backup)
4. **AWS RDS Automated Backups**
5. **Google Cloud SQL Backups**

### S3 Lifecycle Policy

```json
{
  "Rules": [
    {
      "Id": "Archive old backups",
      "Status": "Enabled",
      "Prefix": "backups/",
      "Transitions": [
        {
          "Days": 30,
          "StorageClass": "GLACIER"
        }
      ],
      "Expiration": {
        "Days": 365
      }
    }
  ]
}
```

---

**Last Updated**: March 22, 2024  
**Status**: Production Ready ✅  
**Critical**: Follow backup schedule religiously!

