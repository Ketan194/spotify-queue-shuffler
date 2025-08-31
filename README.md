# Spotify Queue Shuffler

A Python program that randomly shuffles the currently active Spotify queue.
Built using Spotify web API and Spotipy library.

## Features

- Connects to and authenticates your Spotify account with OAuth.
- Finds currently active device, playlist, and queue.
- Randomly shuffles songs in the current queue.

## Requirements

- Python 3.8+
- Spotify Premium account (required to allow modifying of playback state).
- A registered Spotify Developer application with Client ID, Client Secret, and
Redirect URI.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Ketan194/spotify-queue-shuffler.git
cd spotify-queue-shuffler
```

2. Install Dependencies:

```bash
pip install requirements.txt
```

3. Configure Spotify API credentials:

- Go to [Spotify Developer Dashboard](https://developer.spotify.com/) and
create a developer account.
- Create an application and copy the Client Id and Client Secret.
  - For the redirect URI you can use `https://localhost:8080` or another URI
    you have.
- Save credentials in a `.env` file, or set the environment variables directly.
  - Using `.env` file:
    - Create a `.env` file and save the credentials in the following manner:

        ```env
        export SPOTIPY_CLIENT_ID=your-client-id
        export SPOTIPY_CLIENT_SECRET=your-client-secret
        export SPOTIPY_REDIRECT_URI=http://localhost:8080
        ```

    - Source the `.env` file to set the environment variables.

  - Exporting directly:
    - Run the following commands in your terminal:

        ```bash
        export SPOTIPY_CLIENT_ID="your-client-id"
        export SPOTIPY_CLIENT_SECRET="your-client-secret"
        export SPOTIPY_REDIRECT_URI="http://localhost:8080"
        ```

## Usage

1. Add songs to your queue in Spotify (either through the app or on the website).

2. While a song is playing run the program from the command line:

```bash
python queueShuffler.py
```

The program will:

1. Authenticate your Spotify account and find which device is being used.
2. Find the currently playing track.
3. Shuffle the rest of the queue you made.
4. Continue playing the song you originally had playing.

## Notes

- You must have a Premium account for Spotify.
  - Managing the queue is a premium feature on Spotify.
- Ensure a track is already playing so that the program can detect which device
is being used.

## Roadmap

- Improve CLI commands.
- Create GUI for improved interactivity.
- Allows songs to be paired (so they always play together).

## Licence

MIT Licence
