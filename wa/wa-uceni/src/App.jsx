import { useState } from 'react';
const App = () => {
    const [count, setCount] = useState(0);
    return (
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100vh'}}>
            <button onClick={() => setCount(count + 1)}>Click me</button>
           <p>{count}</p>
        </div>
    );
};

export default App;