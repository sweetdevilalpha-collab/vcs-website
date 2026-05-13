#!/bin/bash

echo "=========================================="
echo "  VCS WEBSITE - VERCEL DEPLOYMENT"
echo "=========================================="
echo ""
echo "🚀 Deploying to Vercel..."
echo ""

# Check if vercel is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found!"
    echo "Install it with: npm install -g vercel"
    exit 1
fi

echo "✅ Vercel CLI found"
echo ""

# Deploy to production
echo "📦 Starting deployment..."
vercel --prod

echo ""
echo "=========================================="
echo "  Deployment Complete!"
echo "=========================================="
