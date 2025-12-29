import React, { useState, useEffect } from 'react';
import axios from 'axios';
import DeviceChart from './components/DeviceChart';
import './App.css';

const API_URL = 'http://127.0.0.1:8000/api';

function App() {
  const [devices, setDevices] = useState([]);
  const [selectedDevice, setSelectedDevice] = useState(null);
  const [trafficData, setTrafficData] = useState([]);

  useEffect(() => {
    // Fetch device status on component mount
    axios.get(`${API_URL}/status/`)
      .then(response => {
        setDevices(response.data);
        if (response.data.length > 0) {
          setSelectedDevice(response.data[0]); // Auto-select first device
        }
      })
      .catch(error => console.error("Error fetching device status:", error));
  }, []);

  useEffect(() => {
    if (selectedDevice) {
      // Fetch traffic data whenever a new device is selected
      axios.get(`${API_URL}/traffic/${selectedDevice.id}/`)
        .then(response => {
          setTrafficData(response.data);
        })
        .catch(error => console.error("Error fetching traffic data:", error));
    }
  }, [selectedDevice]);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Advanced Network Monitor</h1>
      </header>
      <main>
        <div className="device-list">
          <h2>Device Status</h2>
          <ul>
            {devices.map(device => (
              <li
                key={device.id}
                onClick={() => setSelectedDevice(device)}
                className={selectedDevice && selectedDevice.id === device.id ? 'selected' : ''}
              >
                <strong>{device.name}</strong> ({device.ip})
                <span className={`status ${device.status.toLowerCase()}`}>{device.status}</span>
                <p>{device.detail}</p>
              </li>
            ))}
          </ul>
        </div>
        <div className="dashboard">
          {selectedDevice ? (
            <>
              <h2>Traffic for {selectedDevice.name}</h2>
              <DeviceChart data={trafficData} />
            </>
          ) : (
            <p>Select a device to view its traffic.</p>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;