from pytubefix import YouTube
import subprocess
import os
import imageio_ffmpeg as ffmpeg

def on_progress(stream, chunk, bytes_remaining):
    total_size = stream.filesize
    bytes_downloaded = total_size - bytes_remaining
    percentage = (bytes_downloaded / total_size) * 100
    bar_length = 40
    filled = int(bar_length * bytes_downloaded // total_size)
    bar = '█' * filled + '░' * (bar_length - filled)
    print(f'\r[{bar}] {percentage:.1f}%', end='', flush=True)

def on_complete(stream, file_path):
    print(f'\n')

def merge_audio_video(video_path, audio_path, output_path):
    """Merge video and audio streams using ffmpeg"""
    try:
        print("Merging audio and video...")
        ffmpeg_exe = ffmpeg.get_ffmpeg_exe()
        command = [
            ffmpeg_exe,
            '-i', video_path,
            '-i', audio_path,
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-strict', 'experimental',
            output_path,
            '-y'
        ]
        subprocess.run(command, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Remove temporary files
        os.remove(video_path)
        os.remove(audio_path)
        print("Merge completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error merging audio and video: {e}")
        return False
    except Exception as e:
        print(f"An error occurred during merge: {e}")
        return False

def DownloadVideo(url, on_progress_callback=None, on_complete_callback=None):
    try:
        video = YouTube(url, on_progress_callback=on_progress, on_complete_callback=on_complete)
        title = video.title
        downloads_path = "C:\\Users\\manol\\Downloads"
        
        # Get best video stream (without audio)
        print(f"Downloading video: {title}")
        video_stream = video.streams.filter(progressive=False, file_extension='mp4').order_by('resolution').desc().first()
        if video_stream is None:
            video_stream = video.streams.get_highest_resolution()
        
        video_file = video_stream.download(output_path=downloads_path, filename=f"{title}_video.mp4")
        print(f"Video stream downloaded successfully.")
        
        # Get best audio stream
        print(f"Downloading audio: {title}")
        audio_stream = video.streams.filter(only_audio=True).first()
        audio_file = audio_stream.download(output_path=downloads_path, filename=f"{title}_audio.mp4")
        print(f"Audio stream downloaded successfully.")
        
        # Merge audio and video
        output_file = os.path.join(downloads_path, f"{title}.mp4")
        merge_audio_video(video_file, audio_file, output_file)
        print(f"Video '{title}' with audio merged successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

def DownloadAudio(url):
    try:
        video = YouTube(url, on_progress_callback=on_progress, on_complete_callback=on_complete)
        title = video.title
        print(f"Downloading audio: {title}")
        video.streams.get_audio_only().download(output_path="C:\\Users\\manol\\Downloads", filename=f"{title}.mp3")
        print(f"Audio from '{title}' downloaded successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

def DownLoadPlaylist(url):
    try:
        playlist = YouTube(url)
        for video in playlist.videos:
            title = video.title
            print(f"Downloading: {title}")
            video.streams.get_highest_resolution(False).download(output_path="C:\\Users\\manol\\Downloads", filename=f"{title}.mp4")
            print(f"Video '{title}' from playlist downloaded successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

def DownLoadPrivateVideo(url):
    try:
        video = YouTube(url, use_oauth=True, allow_oauth_cache=True, on_progress_callback=on_progress, on_complete_callback=on_complete)
        title = video.title
        print(f"Downloading private video: {title}")
        video.streams.get_highest_resolution(False).download(output_path="C:\\Users\\manol\\Downloads", filename=f"{title}.mp4")
        print(f"Private video '{title}' downloaded successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    url = input("Enter the YouTube video URL: ")
    print("Choose an option:")
    print("1. Download Video")
    print("2. Download Audio")
    print("3. Download Playlist")
    print("4. Download Private Video")
    choice = input("Enter your choice (1-4): ")
    if choice == '1':
        DownloadVideo(url)
    elif choice == '2':
        DownloadAudio(url)
    elif choice == '3':
        DownLoadPlaylist(url)
    elif choice == '4':
        DownLoadPrivateVideo(url)
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()