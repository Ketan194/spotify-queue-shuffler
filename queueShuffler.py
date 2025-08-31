import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import random
import os


class queueShuffler:
    def __init__(self):
        """ Initialize the spotipy instance and authorize the user
            Initialize the sentinel track
        """
        # load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))  # Load environment variables from .env file
        # print("CLIENT_ID:", os.getenv("SPOTIPY_CLIENT_ID"))  # Debugging line to check if env variable is loaded
        # print("Client Secret:", os.getenv("SPOTIPY_CLIENT_SECRET"))  # Debugging line to check if env variable is loaded
        self.sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=os.getenv("SPOTIPY_CLIENT_ID"),
                                                            client_secret=os.getenv("SPOTIPY_CLIENT_SECRET"),
                                                            redirect_uri=os.getenv("SPOTIPY_REDIRECT_URI"),
                                                            scope="user-read-currently-playing user-read-playback-state user-modify-playback-state"))
        self.sentinelTrackUri = "spotify:track:4kW2w78NfBjv4jNlhuXvIV"

    def get_playing(self):
        """ Get the currently playing track from spotify (this will also determine the device which is being used).
            If nothing is playing an error will be returned.

        Returns:
            String: The uri of the currently playing track
        """
        try:
            results = self.sp.current_user_playing_track()
            print(f"Currently Playing: {results['item']['name']}")
            return results['item']['uri']
        except:
            print("Noting is playing. \n Make sure a song is playing in order to randomize the queue.\n")

    def get_queue(self):
        """ Goes through the queue until either the sentinel track is found or the failsafe is hit.
            Adds the uri for every song to a list which represents the queue.
            On rare occasions the function does not stop when the sentinel track is found, for that reason a failsafe was coded in.
            If more than 80 songs are parsed then the failsafe will stop going through the queue and will make the new queue using those 80 songs.

        Returns:
            String: uri of the currently playing song
            List: List of all uri's in queue
        """
        self.sp.add_to_queue(self.sentinelTrackUri)  # Add sentinel track to queue
        full_queue = []
        count = 0

        playing = self.get_playing()  # Get the track that is currently playing.

        print("Getting User Queue... You may hear bits of the songs in your queue")

        while True:
            results = self.sp.queue()  # Get the queue (max of 20 tracks)
            for idx, item in enumerate(results['queue']):  # Loop through queue
                count += 1
                if (item['uri'] == self.sentinelTrackUri or count > 80):  # If sentinel track (or failsafe is met) return the queue
                    self.sp.next_track()  # Plays the sentinel track
                    self.sp.pause_playback()  # Pauses the sentinel track
                    print("Sentinel Track Hit")
                    return playing, full_queue
                full_queue.append(item['uri'])  # Add track to queue
                self.sp.next_track()

    def make_new_queue(self, first, uris):
        """ Will shuffle the list of uri's and then add them back to Spotify's queue.
            Using the shuffle function from python's random library does not shuffle the list as randomly users may want.
            For that reason random.shuffle() is called on the list multiple times.

        Args:
            first (String): The uri of the track that was playing when code was run.
            uris (List): List of the uri's in the queue that needs to be shuffled then added back.
        """
        print("Shuffling Queue... This may take a while")
        self.sp.add_to_queue(first)  # Add the first track to queue so it plays first
        random.shuffle(uris)
        random.shuffle(uris)

        for uri in uris:  # Go through the shuffled queue and add each track back to queue
            self.sp.add_to_queue(uri)
        print("Shuffling Done! \nEnjoy!!")

    def shuffle(self):
        """ Main function of queueShuffler class.
            Contains the primary logic and oversees the execution of above helper functions.
        """
        first, q = self.get_queue()  # First get the queue
        self.make_new_queue(first, q)  # Shuffle the queue and add it back
        self.sp.next_track()  # Play the next track so the sentinel track is no longer playing


def main():
    shuffler = queueShuffler()
    shuffler.shuffle()


if __name__ == "__main__":
    main()
