# YouTube Video Captions API

This project is a simple Flask application that provides an API to fetch video captions from YouTube using the `youtube-transcript-api` library.

## Features

- Accepts a video ID via a GET request.
- Returns the video transcript in JSON format.
- The response contains a key `captions` with the transcript text.

## Installation

1. Clone the repository:

   ```
   git clone https://github.com/yourusername/youtube-video-captions.git
   ```

2. Navigate to the project directory:

   ```
   cd youtube-video-captions
   ```

3. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:

   ```
   python app.py
   ```

2. Make a GET request to the API endpoint with the video ID:

   ```
   GET http://127.0.0.1:5000/captions?videoid=<VIDEO_ID>
   ```

   Replace `<VIDEO_ID>` with the actual ID of the YouTube video.

## Example Response

```json
{
    "captions": "This is the transcript text of the video."
}
```

## License

This project is licensed under the MIT License.