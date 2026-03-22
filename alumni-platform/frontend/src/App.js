import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

function App() {
  const [currentPage, setCurrentPage] = useState('landing');
  const [user, setUser] = useState(null);
  const [users, setUsers] = useState([]);
  const [programs, setPrograms] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (token) {
      fetchUserProfile();
    }
  }, []);

  const fetchUserProfile = async () => {
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.get(`${API_URL}/users/me/`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setUser(response.data);
      setCurrentPage('dashboard');
    } catch (error) {
      console.error('Error fetching profile:', error);
      localStorage.removeItem('access_token');
    }
  };

  const handleOTPLogin = async (email) => {
    setLoading(true);
    try {
      const sendResponse = await axios.post(`${API_URL}/users/send_otp/`, { email });
      alert(`OTP sent! (Test OTP: ${sendResponse.data.otp})`);
      
      const otp = prompt('Enter OTP:');
      const verifyResponse = await axios.post(`${API_URL}/users/verify_otp/`, {
        email,
        otp
      });
      
      localStorage.setItem('access_token', verifyResponse.data.access);
      localStorage.setItem('refresh_token', verifyResponse.data.refresh);
      
      setUser(verifyResponse.data);
      setCurrentPage('dashboard');
    } catch (error) {
      alert('Login failed: ' + error.response?.data?.error);
    }
    setLoading(false);
  };

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    setUser(null);
    setCurrentPage('landing');
  };

  const fetchMentors = async () => {
    try {
      const response = await axios.get(`${API_URL}/users/profiles/`);
      const mentors = response.data.filter(p => p.user_type === 'mentor');
      setUsers(mentors);
    } catch (error) {
      console.error('Error fetching mentors:', error);
    }
  };

  const fetchPrograms = async () => {
    try {
      const token = localStorage.getItem('access_token');
      const response = await axios.get(`${API_URL}/mentorship/programs/`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setPrograms(response.data);
    } catch (error) {
      console.error('Error fetching programs:', error);
    }
  };

  useEffect(() => {
    if (currentPage === 'mentors') fetchMentors();
    if (currentPage === 'dashboard' && user) fetchPrograms();
  }, [currentPage, user]);

  return (
    <div className="App">
      <nav className="navbar">
        <div className="nav-container">
          <h1 className="logo">🎓 IIT(ISM) Mentor</h1>
          <div className="nav-links">
            <button onClick={() => setCurrentPage('landing')} className="nav-btn">Home</button>
            {user && (
              <>
                <button onClick={() => setCurrentPage('dashboard')} className="nav-btn">Dashboard</button>
                <button onClick={() => setCurrentPage('mentors')} className="nav-btn">Find Mentor</button>
                <button onClick={handleLogout} className="nav-btn logout-btn">Logout ({user.email})</button>
              </>
            )}
            {!user && (
              <button onClick={() => setCurrentPage('login')} className="nav-btn login-btn">Login</button>
            )}
          </div>
        </div>
      </nav>

      <div className="container">
        {currentPage === 'landing' && (
          <section className="hero">
            <h1>Connect, Mentor, Inspire</h1>
            <p>A professional network for IIT(ISM) Dhanbad alumni to mentor and develop the next generation.</p>
            <button onClick={() => setCurrentPage('login')} className="cta-btn">Get Started</button>
            
            <div className="features">
              <div className="feature-card">
                <h3>🌐 Verified Alumni</h3>
                <p>Exclusive network of verified IIT(ISM) alumni</p>
              </div>
              <div className="feature-card">
                <h3>👥 Smart Matching</h3>
                <p>Find perfect mentor-mentee matches</p>
              </div>
              <div className="feature-card">
                <h3>📊 Track Progress</h3>
                <p>Monitor mentorship outcomes and goals</p>
              </div>
            </div>
          </section>
        )}

        {currentPage === 'login' && !user && (
          <section className="login-section">
            <div className="login-card">
              <h2>Login with OTP</h2>
              <form onSubmit={(e) => {
                e.preventDefault();
                handleOTPLogin(e.target.email.value);
              }}>
                <input type="email" name="email" placeholder="Enter your email" required />
                <button type="submit" disabled={loading}>{loading ? 'Sending...' : 'Send OTP'}</button>
              </form>
            </div>
          </section>
        )}

        {currentPage === 'dashboard' && user && (
          <section className="dashboard">
            <h2>Welcome, {user.first_name || 'User'}!</h2>
            <div className="stats">
              <div className="stat-card">
                <h3>Active Programs</h3>
                <p className="stat-number">{programs.length}</p>
              </div>
              <div className="stat-card">
                <h3>Mentorship Hours</h3>
                <p className="stat-number">{programs.reduce((sum, p) => sum + p.total_hours, 0)}</p>
              </div>
            </div>
            <div className="programs-list">
              <h3>Your Mentorship Programs</h3>
              {programs.length === 0 ? (
                <p>No programs yet. <button onClick={() => setCurrentPage('mentors')} className="link-btn">Find a mentor →</button></p>
              ) : (
                programs.map(program => (
                  <div key={program.id} className="program-item">
                    <h4>{program.title}</h4>
                    <p>Mentor: {program.mentor_name}</p>
                    <p>Status: <span className="status">{program.status}</span></p>
                    <p>Sessions: {program.total_sessions_completed}/{program.total_sessions_planned}</p>
                  </div>
                ))
              )}
            </div>
          </section>
        )}

        {currentPage === 'mentors' && (
          <section className="mentors-section">
            <h2>Find Your Perfect Mentor</h2>
            <div className="mentors-grid">
              {users.length === 0 ? (
                <p>Loading mentors...</p>
              ) : (
                users.map(mentor => (
                  <div key={mentor.id} className="mentor-card">
                    <h3>{mentor.user.first_name} {mentor.user.last_name}</h3>
                    <p className="company">{mentor.company || 'Company not specified'}</p>
                    <p className="position">{mentor.position || 'Position not specified'}</p>
                    <p className="bio">{mentor.bio || 'No bio available'}</p>
                    <div className="mentor-info">
                      <span className="badge">Exp: {mentor.years_experience}y</span>
                      <span className="badge">{mentor.department || 'N/A'}</span>
                    </div>
                    <button className="connect-btn">Connect with Mentor</button>
                  </div>
                ))
              )}
            </div>
          </section>
        )}
      </div>

      <footer className="footer">
        <p>&copy; 2024 IIT(ISM) Dhanbad Alumni Mentoring Platform</p>
      </footer>
    </div>
  );
}

export default App;
