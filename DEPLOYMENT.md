# Shangazi Backend — Render Deployment Guide

## What runs on deploy

The `render.yaml` build command runs:
```
pip install -r requirements.txt && flask db upgrade
```

This means **every deploy automatically runs pending migrations**. Tables are
created on first deploy; only diffs are applied on subsequent deploys.

## Required Environment Variables (set in Render dashboard)

| Variable | Example | Notes |
|---|---|---|
| `FLASK_ENV` | `production` | Already set in render.yaml |
| `FLASK_APP` | `wsgi:app` | Already set in render.yaml |
| `SECRET_KEY` | (generate) | `python -c "import secrets; print(secrets.token_hex(32))"` |
| `JWT_SECRET_KEY` | (generate) | Same command as above |
| `DATABASE_URL` | `postgresql://...` | Render PostgreSQL internal URL |
| `FRONTEND_URL` | `https://shangazi.netlify.app` | Your frontend URL, **no trailing slash** |
| `DARAJA_CONSUMER_KEY` | `abc123` | From Safaricom developer portal |
| `DARAJA_CONSUMER_SECRET` | `xyz789` | From Safaricom developer portal |
| `DARAJA_SHORTCODE` | `174379` | Sandbox: 174379 |
| `DARAJA_PASSKEY` | `bfb2...` | From Safaricom developer portal |
| `DARAJA_CALLBACK_URL` | `https://shangazib.onrender.com/api/daraja/callback` | Must be public HTTPS |
| `DARAJA_ENV` | `sandbox` | `sandbox` or `production` |
| `CLOUDINARY_CLOUD_NAME` | `mycloud` | From Cloudinary dashboard |
| `CLOUDINARY_API_KEY` | `123456` | From Cloudinary dashboard |
| `CLOUDINARY_API_SECRET` | `abc...` | From Cloudinary dashboard |

## After first deploy — seed the admin user

In Render dashboard → your backend service → **Shell**:
```bash
flask seed-admin
```
Make sure these are set first:
- `INITIAL_ADMIN_EMAIL`
- `INITIAL_ADMIN_PASSWORD`
- `INITIAL_ADMIN_USERNAME` (optional, defaults to `superadmin`)

## Diagnosing issues

1. Check `https://shangazib.onrender.com/api/health` — shows DB connection status
2. Check `https://shangazib.onrender.com/api/debug/config` — shows which env vars are set
3. Check Render logs — `[wsgi]` prefixed lines appear at startup before any request

## Common failures

| Symptom | Cause | Fix |
|---|---|---|
| 500 on all routes | DB tables don't exist | Run `flask db upgrade` in Render Shell |
| 500 on login only | `user_roles` enum conflict | Drop and recreate DB, redeploy |
| CORS error in browser | `FRONTEND_URL` mismatch | Must exactly match frontend URL, no trailing slash |
| Login works locally but not on Render | `DATABASE_URL` points to wrong DB | Check Render env vars |
| STK push 400 error | Wrong Daraja credentials | Verify in Safaricom portal, check `DARAJA_ENV` |
