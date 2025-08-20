"""
YouTube Video Downloader

This program uses the 'pytube' library to download content from YouTube.
It provides options to download a single video or an entire playlist,
with the ability to choose video quality or download audio only.

How to run:
1. Install the pytube library: pip install pytube
2. Run this script: python your_file_name.py
"""

from pytube import YouTube, Playlist
from pytube.exceptions import PytubeError
import sys

def show_video_details(link):
    """
    Fetches and displays the title and thumbnail URL of a given YouTube video link.
    """
    try:
        yt = YouTube(link)
        print("\n" + "=" * 50)
        print(f"🎬 Title: {yt.title}")
        print(f"🖼️ Thumbnail URL: {yt.thumbnail_url}")
        print("=" * 50)
        return yt
    except PytubeError as e:
        print(f"Error: Could not retrieve video details. Please check the URL.")
        print(f"Details: {e}")
        return None

def download_video_or_audio(yt_object):
    """
    Presents options to the user to download a video or audio file.
    """
    print("\nSelect a download option:")
    print("1. Download highest quality video (MP4)")
    print("2. Download audio only (MP4)")
    
    try:
        choice = int(input("Enter your choice (1 or 2): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if choice == 1:
        download_highest_quality_video(yt_object)
    elif choice == 2:
        download_audio_only(yt_object)
    else:
        print("Invalid choice. Please select 1 or 2.")

def download_highest_quality_video(yt_object):
    """
    Downloads the highest resolution progressive stream (video with audio) available.
    """
    print("Fetching highest quality video stream...")
    try:
        stream = yt_object.streams.get_highest_resolution()
        if not stream:
            print("No video stream found with audio. Listing all streams instead...")
            list_and_download_streams(yt_object)
            return

        print(f"Downloading: '{yt_object.title}' ({stream.resolution})")
        stream.download()
        print("✅ Download successful!")
    except Exception as e:
        print(f"An error occurred during video download: {e}")

def list_and_download_streams(yt_object):
    """
    Lists all available streams (video, audio, etc.) and allows the user to choose one.
    """
    print("Listing all available streams:")
    # Get all streams and sort them by resolution
    all_streams = yt_object.streams.order_by('resolution').desc()
    
    # Use enumerate to display a numbered list for the user
    for i, stream in enumerate(all_streams):
        print(f"{i + 1}: {stream}")
    
    try:
        stream_index = int(input("Enter the number of the stream to download: ")) - 1
        if 0 <= stream_index < len(all_streams):
            selected_stream = all_streams[stream_index]
            print(f"Downloading: '{yt_object.title}' ({selected_stream.mime_type}, {selected_stream.resolution or 'audio-only'})")
            selected_stream.download()
            print("✅ Download successful!")
        else:
            print("Invalid stream number.")
    except (ValueError, IndexError):
        print("Invalid input. Please enter a valid number from the list.")
    except Exception as e:
        print(f"An error occurred during stream download: {e}")

def download_audio_only(yt_object):
    """
    Downloads the highest quality audio-only stream.
    """
    print("Fetching highest quality audio stream...")
    try:
        # Filter for streams that are only audio and download the first one found
        audio_stream = yt_object.streams.filter(only_audio=True).first()
        if audio_stream:
            print(f"Downloading audio for: '{yt_object.title}'")
            audio_stream.download()
            print("✅ Audio download successful!")
        else:
            print("No audio stream found.")
    except Exception as e:
        print(f"An error occurred during audio download: {e}")

def download_playlist(link):
    """
    Downloads all videos from a given YouTube playlist link.
    """
    try:
        py = Playlist(link)
        print("\n" + "=" * 50)
        print(f"🎶 Downloading playlist: {py.title} ({len(py.videos)} videos)")
        print("=" * 50)

        for video in py.videos:
            try:
                print(f"Downloading video: '{video.title}'")
                video.streams.first().download()
                print("Download successful.")
            except Exception as e:
                print(f"Could not download video '{video.title}'. Skipping. Error: {e}")
        
        print("\n✅ Playlist download complete!")
    except PytubeError as e:
        print(f"Error: Could not retrieve playlist. Please check the URL.")
        print(f"Details: {e}")


def main():
    """
    Main function to run the YouTube downloader interface.
    """
    print("Welcome to the YouTube Downloader!")
    
    while True:
        print("\n" + "*" * 50)
        print("Choose an option:")
        print("1. Download a single video")
        print("2. Download a complete playlist")
        print("3. Exit")
        
        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == '1':
            link = input("Enter the YouTube video URL: ")
            yt_video = show_video_details(link)
            if yt_video:
                download_video_or_audio(yt_video)
        elif choice == '2':
            link = input("Enter the YouTube playlist URL: ")
            download_playlist(link)
        elif choice == '3':
            print("Exiting. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
