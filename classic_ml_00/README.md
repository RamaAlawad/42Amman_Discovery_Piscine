# Module 0: Expert System
 
A simulated outside temperature (ex00) feeds a rule-based air conditioner (ex01).
 
## 1. Overall workflow
 
```mermaid
flowchart LR
    S[/season/] --> E["ex00: environment.py<br>(the weather)"]
    E -- "one temperature per second (pipe)" --> X["ex01: expert_system.py<br>(the air conditioner)"]
    T[/min and max/] --> X
    X --> O[/"outside - action - indoor"/]
```
 
## 2. ex00: simulating the weather
 
```mermaid
flowchart TD
    A[Read season] --> B{Valid?}
    B -- No --> C[Print usage and exit]
    B -- Yes --> D["hour = 0"]
    D --> F["Compute temperature"]
    F --> G[Print it]
    G --> H["hour = (hour + 0.5) % 24<br>wait 1 second"]
    H --> F
```
 
The loop runs until Ctrl+C. 1 second = 30 simulated minutes.
 
`T = average + amplitude * sin(2π * (hour - 9) / 24) + noise`
 
| Season | Average | Amplitude |
|--------|---------|-----------|
| winter | 8  | 5 |
| spring | 17 | 7 |
| summer | 27 | 8 |
| autumn | 20 | 6 |
 
The peak is at 15:00, the lowest point at 03:00. Noise is between -0.3 and 0.3.
These values are our own approximations, not real weather data.
 
## 3. ex01: one time slice
 
```mermaid
flowchart TD
    A[Read outside temperature] --> B["First value?<br>indoor = outside"]
    B --> C[Apply the rules to get the action]
    C --> D[Update indoor temperature]
    D --> E[Print the line]
    E --> A
```
 
## 4. ex01: the state machine
 
`target = (min + max) / 2`
 
```mermaid
stateDiagram-v2
    [*] --> nothing
    nothing --> heating: indoor < min
    nothing --> cooling: indoor > max
    heating --> nothing: indoor >= target
    cooling --> nothing: indoor <= target
```
 
| Action  | Effect on indoor temperature |
|---------|------------------------------|
| heating | +0.5 |
| cooling | -0.5 |
| nothing | moves 0.25 toward outside, without passing it |
 
## 5. How to run
 
From the folder that contains `ex00` and `ex01`:
 
```bash
python3 ex00/environment.py spring | python3 ex01/expert_system.py 13 15
```
 
### Windows (PowerShell)
 
PowerShell may hold the pipe until the first program ends, so nothing is shown.
Run the command through `cmd` instead:
 
```powershell
cmd /c "python3 ex00/environment.py spring | python3 ex01/expert_system.py 13 15"
```
 
Stop with Ctrl+C.
 