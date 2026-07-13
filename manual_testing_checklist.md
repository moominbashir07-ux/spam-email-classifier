# Manual Testing Checklist

## 1. Setup
- [ ] Application starts locally without errors (`docker-compose up`).
- [ ] Backend is accessible at `http://localhost:8000/docs`.
- [ ] Frontend is accessible at `http://localhost:3000`.

## 2. Core Workflows
- [ ] Inputting text into the Analyzer returns a correct prediction.
- [ ] The confidence meter and probability bars update based on the result.
- [ ] The Prediction Timeline shows the new prediction immediately.
- [ ] Clearing the Timeline works successfully.

## 3. Edge Cases
- [ ] Empty text submission is disabled/handled properly.
- [ ] Very long text (50k chars) is handled without crashing.
- [ ] Disconnecting the backend displays the correct degraded/offline UI.
- [ ] Reconnecting the backend restores the "Online" status.
