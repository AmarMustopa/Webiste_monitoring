# ⚡ COMMAND CHEATSHEET - Smart Aquarium Dashboard

## 🚀 INSTALASI & MENJALANKAN

### Metode 1: Quick Start (Paling Mudah!)
```bash
# Double-click files ini:
install.bat     # Install dependencies
start.bat       # Jalankan aplikasi
```

### Metode 2: NPM Commands
```bash
# Masuk ke folder project
cd c:\PROJECT_PM\smart-aquarium\frontend

# Install dependencies (pertama kali saja)
npm install

# Jalankan development server
npm run dev

# Build untuk production
npm run build

# Preview production build
npm run preview
```

### Metode 3: PowerShell
```powershell
cd c:\PROJECT_PM\smart-aquarium\frontend
npm install
npm run dev
```

---

## 📦 NPM COMMANDS

### Development
```bash
npm run dev          # Start dev server (localhost:5173)
npm run dev -- --host  # Allow network access
```

### Production
```bash
npm run build        # Build untuk production (dist/)
npm run preview      # Preview production build
```

### Package Management
```bash
npm install          # Install semua dependencies
npm install --save <package>    # Install & save to dependencies
npm install --save-dev <package>  # Install & save to devDependencies
npm update           # Update semua packages
npm list             # List installed packages
npm outdated         # Check outdated packages
```

---

## 🔧 VITE COMMANDS

### Dev Server
```bash
vite                # Start dev server
vite --port 3000    # Custom port
vite --host         # Expose to network
vite --open         # Auto open browser
```

### Build
```bash
vite build          # Build untuk production
vite preview        # Preview production build
```

---

## 🎨 TAILWIND COMMANDS

### Generate CSS
```bash
npx tailwindcss -i ./src/index.css -o ./dist/output.css --watch
```

### Purge Unused CSS (auto in production build)
```bash
npm run build       # Auto purge saat build
```

---

## 📂 FILE OPERATIONS

### Navigate
```bash
cd c:\PROJECT_PM\smart-aquarium\frontend  # Masuk folder
cd src\components                         # Masuk components
cd ..                                     # Naik 1 level
dir                                       # List files (PowerShell)
ls                                        # List files (bash)
```

### View Files
```bash
cat README.md       # Display file content
code .              # Open in VS Code
notepad README.md   # Open in Notepad
```

---

## 🔍 GIT COMMANDS (Optional)

### Initialize
```bash
git init                        # Initialize git repo
git add .                       # Add all files
git commit -m "Initial commit"  # First commit
```

### Common Operations
```bash
git status                      # Check status
git add .                       # Stage all changes
git commit -m "message"         # Commit changes
git log                         # View history
git diff                        # View changes
```

---

## 🐛 DEBUGGING COMMANDS

### Check Installation
```bash
node -v             # Check Node.js version
npm -v              # Check npm version
npm list react      # Check React version
npm list recharts   # Check Recharts version
```

### Clear Cache
```bash
npm cache clean --force         # Clear npm cache
rm -rf node_modules             # Delete node_modules
rm package-lock.json            # Delete lock file
npm install                     # Reinstall
```

### Fix Issues
```bash
npm audit           # Check vulnerabilities
npm audit fix       # Auto fix issues
npm update          # Update packages
```

---

## 📱 BROWSER COMMANDS

### Default URLs
```
Development:  http://localhost:5173
Network:      http://[your-ip]:5173
```

### Keyboard Shortcuts (in browser)
```
Ctrl + Shift + R    # Hard reload (clear cache)
F12                 # Open DevTools
Ctrl + Shift + I    # Open DevTools (alternate)
Ctrl + Shift + C    # Inspect element
```

---

## 🔥 COMMON TASKS

### 1. First Time Setup
```bash
cd c:\PROJECT_PM\smart-aquarium\frontend
npm install
npm run dev
# Open http://localhost:5173
```

### 2. Daily Development
```bash
cd c:\PROJECT_PM\smart-aquarium\frontend
npm run dev
# Edit files in src/
# Save → Auto refresh
```

### 3. Add New Package
```bash
npm install <package-name>
# Example:
npm install axios
npm install moment
npm install lodash
```

### 4. Build & Deploy
```bash
npm run build
# Upload dist/ folder to server
```

### 5. Troubleshooting
```bash
# Port sudah digunakan
# Edit vite.config.js, ubah port

# Tailwind tidak muncul
npm install
npm run dev

# Module not found
npm install
rm -rf node_modules
npm install
```

---

## 📊 PROJECT COMMANDS

### View Structure
```bash
tree /F             # Show file tree (Windows)
tree -L 3           # Show 3 levels (Linux/Mac)
dir /s              # List all files recursively
```

### Count Lines
```bash
# PowerShell
(Get-ChildItem -Recurse -Include *.jsx,*.js | Get-Content).Length

# Linux/Mac
find . -name "*.jsx" -o -name "*.js" | xargs wc -l
```

---

## 🎯 QUICK ACTIONS

### Start Fresh
```bash
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Update All Dependencies
```bash
npm update
npm install
```

### Check Bundle Size
```bash
npm run build
# Check dist/ folder size
```

### Analyze Build
```bash
npm run build -- --mode analyze
```

---

## 🔐 PORT MANAGEMENT

### Check Port Usage
```powershell
# PowerShell
netstat -ano | findstr :5173

# Find & kill process
taskkill /PID <PID> /F
```

### Change Port (in vite.config.js)
```javascript
export default {
  server: {
    port: 3000  // Change to any port
  }
}
```

---

## 📝 EDITING COMMANDS

### Open in Editor
```bash
code .                          # VS Code
code src/components/Header.jsx  # Specific file
notepad README.md               # Notepad
```

---

## 🌐 NETWORK COMMANDS

### Test Localhost
```bash
curl http://localhost:5173
# Or open in browser
```

### Share on Network
```bash
npm run dev -- --host
# Access via http://[your-ip]:5173
```

### Get IP Address
```powershell
ipconfig                # Windows
ifconfig                # Linux/Mac
```

---

## 🎨 STYLING COMMANDS

### Tailwind Intellisense (VS Code)
```bash
# Install extension:
code --install-extension bradlc.vscode-tailwindcss
```

### Format Code
```bash
npx prettier --write src/**/*.{js,jsx}
```

---

## 📦 PACKAGE VERSIONS

### Check Current Versions
```bash
npm list react          # Check React version
npm list recharts       # Check Recharts version
npm list tailwindcss    # Check Tailwind version
npm list vite           # Check Vite version
```

### Upgrade Specific Package
```bash
npm install react@latest
npm install recharts@latest
npm install tailwindcss@latest
```

---

## 🚨 EMERGENCY COMMANDS

### Server Not Starting
```bash
# 1. Clear cache
npm cache clean --force

# 2. Delete & reinstall
rm -rf node_modules package-lock.json
npm install

# 3. Check port
netstat -ano | findstr :5173
taskkill /PID <PID> /F

# 4. Restart
npm run dev
```

### Build Failing
```bash
# Check errors
npm run build --verbose

# Clear dist
rm -rf dist

# Rebuild
npm run build
```

### Module Not Found
```bash
# Reinstall specific module
npm install <module-name>

# Or reinstall all
rm -rf node_modules
npm install
```

---

## 📚 DOCUMENTATION COMMANDS

### View Docs
```bash
cat README.md          # View README
cat QUICKSTART.md      # View Quick Start
cat PROJECT_FILES.md   # View File Details
cat RINGKASAN.md       # View Summary
cat STRUKTUR.md        # View Structure
cat COMMANDS.md        # View Commands (this file)
```

### Open in Browser
```bash
start README.md        # Windows
open README.md         # Mac
xdg-open README.md     # Linux
```

---

## 🎯 ALIAS SHORTCUTS (Optional)

### Create Aliases (PowerShell Profile)
```powershell
# Edit profile
notepad $PROFILE

# Add aliases:
function aquarium-dev { cd c:\PROJECT_PM\smart-aquarium\frontend; npm run dev }
function aquarium-build { cd c:\PROJECT_PM\smart-aquarium\frontend; npm run build }
function aquarium-install { cd c:\PROJECT_PM\smart-aquarium\frontend; npm install }

# Usage:
aquarium-dev
aquarium-build
aquarium-install
```

---

## 📊 MONITORING COMMANDS

### Watch File Changes
```bash
npm run dev         # Vite auto-watch
```

### Monitor Performance
```bash
# Open DevTools → Performance tab
# Or use Lighthouse
```

### Check Memory
```bash
# Task Manager → Node.js process
```

---

## 🎉 MOST USED COMMANDS

### Top 5 Commands
```bash
1. npm run dev          # Run development server
2. npm install          # Install dependencies
3. npm run build        # Build for production
4. npm install <pkg>    # Install new package
5. npm update           # Update packages
```

---

## 🔗 USEFUL LINKS

- **Vite Docs**: https://vitejs.dev/
- **React Docs**: https://react.dev/
- **Tailwind Docs**: https://tailwindcss.com/
- **Recharts Docs**: https://recharts.org/
- **Node.js Download**: https://nodejs.org/

---

## 💡 TIPS & TRICKS

### 1. Fast Refresh
```bash
# Vite auto-refresh on save
# Just edit & save files
```

### 2. Hot Module Replacement (HMR)
```bash
# Vite HMR is automatic
# No need to reload browser
```

### 3. Environment Variables
```bash
# Create .env file:
VITE_API_URL=http://localhost:3000

# Use in code:
import.meta.env.VITE_API_URL
```

### 4. Debugging
```javascript
// Use console.log
console.log(sensorData);

// Use React DevTools
// Install extension in browser
```

### 5. Performance
```bash
# Use production build for testing
npm run build
npm run preview
```

---

## 🎯 QUICK REFERENCE CARD

```
╔═══════════════════════════════════════════════╗
║          SMART AQUARIUM COMMANDS              ║
╠═══════════════════════════════════════════════╣
║  npm install      →  Install dependencies     ║
║  npm run dev      →  Start dev server         ║
║  npm run build    →  Build for production     ║
║  npm run preview  →  Preview production       ║
║  Ctrl+C           →  Stop server              ║
║  Ctrl+Shift+R     →  Hard refresh browser     ║
║  F12              →  Open DevTools            ║
╚═══════════════════════════════════════════════╝
```

---

**⚡ Happy Developing! ⚡**
