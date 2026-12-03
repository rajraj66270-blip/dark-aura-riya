name: Dark Aura Riya APK Build

on:
  push:
    branches:
      - main

  workflow_dispatch:

permissions:
  contents: read

jobs:
  build:
    name: Build Android APK
    runs-on: ubuntu-22.04

    steps:
      # Step 1: Checkout Repository
      - name: Checkout Repository
        uses: actions/checkout@v4

      # Step 2: Setup Python 3.10
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.10'

      # Step 3: Install Java 17
      - name: Setup Java 17
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '17'

      # Step 4: Install Linux Dependencies
      - name: Install Dependencies
        run: |
          sudo apt-get update

          sudo apt-get install -y \
            git \
            zip \
            unzip \
            openjdk-17-jdk \
            python3-pip \
            autoconf \
            libtool \
            pkg-config \
            zlib1g-dev \
            libncurses5-dev \
            libncursesw5-dev \
            libtinfo5 \
            cmake \
            libffi-dev \
            libssl-dev \
            automake

      # Step 5: Install Buildozer
      - name: Install Buildozer
        run: |
          python -m pip install --upgrade pip
          python -m pip install --upgrade setuptools wheel
          python -m pip install buildozer

      # Step 6: Install Compatible Cython
      - name: Install Cython 0.29.36
        run: |
          python -m pip install --force-reinstall cython==0.29.36

          cython --version

      # Step 7: Verify Environment
      - name: Verify Environment
        run: |
          python --version
          java -version
          buildozer --version
          cython --version

      # Step 8: Build Android APK
      - name: Build APK
        run: |
          buildozer -v android debug

      # Step 9: Upload APK Artifact
      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: Dark-Aura-Riya-APK
          path: bin/*.apk
          if-no-files-found: error
          retention-days: 14




