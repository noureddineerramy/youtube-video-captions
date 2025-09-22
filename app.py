from flask import Flask, jsonify, request
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter






# is iterable
# for snippet in fetched_transcript:
#     print(snippet.text)

# indexable
# last_snippet = fetched_transcript[-1]

# provides a length
# snippet_count = len(fetched_transcript)

#print the whole transcript into a single file named "{videoid}.txt"
# with open("t.txt", "w", encoding="utf-8") as f:
#     for snippet in fetched_transcript:
#         f.write(snippet.text + "\n")





app = Flask(__name__)

@app.route('/captions', methods=['GET'])
def get_captions():
    video_id = request.args.get('videoid')
    if not video_id:
        return jsonify({'error': 'videoid is required'}), 400

    try:
        ytt_api = YouTubeTranscriptApi()
        transcript = ytt_api.fetch(video_id, languages=['ar'])
        formatter = TextFormatter()
        captions = formatter.format_transcript(transcript)
        return jsonify({'captions': captions})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)