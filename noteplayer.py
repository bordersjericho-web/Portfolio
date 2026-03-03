from notes import Note, INTERVALS
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write


class NotePlayer:
    def __init__(self, notes=None):
        if notes is None:
            notes = []
        self.notes = notes
        self.samplerate = 44100

    def play(self):
        song = np.array([], dtype=np.float32)
        for note in self.notes:

            t = np.linspace(0, note.duration, int(self.samplerate * note.duration), False)
            tone = np.sin(2 * np.pi * note.frequency * t)
            song = np.concatenate((song, tone))
        sd.play(song, self.samplerate)
        sd.wait()
    def save(self):
        song = np.array([], dtype=np.float32)
        for note in self.notes:
            t = np.linspace(0, note.duration, int(self.samplerate * note.duration), False)
            tone = np.sin(2 * np.pi * note.frequency * t)

            fade_len = int(0.01 * self.samplerate)
            envelope = np.ones_like(tone)
            envelope[:fade_len] = np.linspace(0, 1, fade_len)
            envelope[-fade_len:] = np.linspace(1, 0, fade_len)
            tone *= envelope
            song = np.concatenate((song, tone))
        song_int16 = np.int16(song * 32767)
        write("output.wav", self.samplerate, song_int16)

    def list_intervals(self):
        interval_list = []
        for i in range(len(self.notes) - 1):

            if abs(self.notes[i].difference(self.notes[i + 1])) <= 12:
                interval_list.append(INTERVALS[abs(self.notes[i].difference(self.notes[i + 1]))])
            else:
                interval_list.append("Greater")
        return interval_list


    def load(self,notes):
        self.notes = notes

    def get_notes(self):
        return self.notes



