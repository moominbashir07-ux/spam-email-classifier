# Developer Guide

## Local Environment Setup
1. Clone the repository.
2. **Backend:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   uvicorn backend.app:app --reload
   ```
3. **Frontend:**
   ```bash
   npm install
   npm run dev
   ```

## Code Quality Standards
- **Python:** PEP8 compliant. Use `black` for formatting and `flake8` for linting.
- **TypeScript:** Strict mode enabled. Use `eslint` and `prettier`.
- **Testing:** Ensure unit tests cover new logic before opening a PR. Run `pytest` for backend and `npm test` for frontend.

## Making a Release
1. Update versions in `package.json` and `backend/routers/version.py`.
2. Push changes to `main`.
3. Create a GitHub Release. The CI/CD pipeline will automatically build and push Docker images.
