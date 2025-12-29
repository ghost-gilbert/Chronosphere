from flask import Flask, render_template, request, send_file, redirect
from backend import download_video, list_formats, download_audio
import os
import shutil

if not os.path.exists("Videos"):
    os.mkdir("Videos")

app = Flask(__name__)

URL = None

@app.route("/", methods=['GET'])
def hello_world():
    PreviousVideos = os.listdir('Videos')
    print(PreviousVideos)
    for video in PreviousVideos:
        os.remove(f"Videos/{video}")
    return render_template('index.html')

# @app.route("/downloads", methods=['GET','POST'])
# def showDownload():
#     return render_template("downloads.html")

@app.route('/read-form', methods=['POST'])
def read_form():
    data = request.form
    global URL
    URL = data['Link']

    formatSet = set()
    singleton = []

    getData = list_formats(data['Link'])
    for i in getData[0]:
        formatSet.add(i)

    for  i in formatSet:
        singleton.append(i)

    global FormatDict
    FormatDict = getData[1]

    return render_template('downloads.html',FormatList = singleton)


# @app.route("/downloads", methods=['GET','POST'])
# def downloads():

#     return 
@app.route('/downloads', methods=['GET','POST'])
def downloadFunction():
    data = request.form
    WithoutAudio = None
    fileName = None
    try: 
        WithoutAudio = int(data['Without Audio']) 
    except:
        WithoutAudio = 0

    try:
        fileName = data['File Name']
    except:
        fileName = "default"
    
    # print(FormatDict)
    # print(data['pixel'])
    # print(FormatDict[data['pixel']])

    if data['pixel'] == 'audio':
        download_audio(URL)
    else:
        download_video(URL,FormatDict[data['pixel']],fileName, WithoutAudio)

    titles = os.listdir('Videos')

    return send_file(f"Videos/{titles[0]}", as_attachment=True)

if __name__=='__main__':
    app.run()