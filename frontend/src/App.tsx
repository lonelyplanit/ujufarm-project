import React from 'react';
import Map from './components/Map';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>🌱 스마트팜 위치 정보 시스템</h1>
        <p>지도에서 위치를 클릭하여 상세 정보를 확인하세요</p>
      </header>
      <main className="App-main">
        <Map />
      </main>
    </div>
  );
}

export default App;

