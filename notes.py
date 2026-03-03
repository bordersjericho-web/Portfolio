NOTES = {"c": 1,
         "b#": 1,
         "c#": 2,
         "d": 3,
         "d#": 4,
         "e": 5,
         "e#": 6,
         "f": 6,
         "f#": 7,
         "g": 8,
         "g#": 9,
         "a": 10,
         "a#": 11,
         "b": 12}

INTERVALS = {
    0: "U",  # Unison
    1: "m2",  # Minor second
    2: "M2",  # Major second
    3: "m3",  # Minor third
    4: "M3",  # Major third
    5: "P4",  # Perfect fourth
    6: "tt",  # Tritone
    7: "P5",  # Perfect fifth
    8: "m6",  # Minor sixth
    9: "M6",  # Major sixth
    10: "m7",  # Minor seventh
    11: "M7",  # Major seventh
    12: "O"  # Octave
}


class Note:
    def __init__(self, note, duration=4):
        self.duration = duration
        self.note = note
        self.letter = "".join([x for x in note if not x.isdigit()])
        self.octave = int(self.note[len(self.letter):] if self.note[len(self.letter):] != "" else 4)

    def semitones(self):
        return NOTES[self.letter] + (12 * self.octave)

    def difference(self, other):
        return self.semitones() - other.semitones()

    def interval(self,other):
        if abs(self.difference(other)) > 12:
            return "Greater"
        else:
            return INTERVALS[abs(self.difference(other))]
    @property
    def frequency(self):
        return 440 * 2 ** (self.difference(Note("a4")) / 12)
