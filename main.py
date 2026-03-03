from noteplayer import NotePlayer

from notes import Note
import random
player = NotePlayer()

SCALE = ["c#", "d#", "e#", "f#", "g#", "a#", "b#"]
def random_note():
    pitch = random.choice(SCALE)
    octave = random.choice("45")
    duration = random.choice([0.5, 0.5, 0.5, 1, 1, 1, 2, 2, 0.25,0.25,0.25,0.25])
    return Note(pitch + octave, duration)

def random_song(length=20) -> list:
    return [random_note() for _ in range(length)]

def interval_fitness():
    score = 0
    boredom = 0
    last_interval = None
    song_intervals = player.list_intervals()
    for i in range(len(song_intervals)):
        if i + 2 < len(song_intervals):
            thirds = song_intervals[i:i+3]
            if thirds == ["U", "P4", "P5"] or thirds == ["U", "P5", "U"]:
                score += 20
            if thirds == ["U", "U", "U"]:
                score -= 10
            if "Greater" in thirds:
                score -= 20
        if song_intervals[i] in ("m2", "M2"):
            score += 10
        if song_intervals[i] == last_interval:
            boredom += 1
        else:
            boredom = 0

        if boredom > 3:
            score -= 2
        last_interval = song_intervals[i]
    last_interval = player.get_notes()[0].interval(player.get_notes()[-1])
    if last_interval in ("U", "O"):
        score += 50
    return score

def rhythm_fitness():

    score = 0
    rhythm_intervals = [note.duration for note in player.get_notes()]
    for i in range(len(rhythm_intervals) - 1):
        if abs(rhythm_intervals[i] - rhythm_intervals[i+1]) > 1:
            score -= 10
        else:
            score += 10

    return score

def fitness(song):
    player.load(song)

    score = 0

    score += rhythm_fitness()
    score += interval_fitness()

    return score


def crossover(parent1, parent2):
    child = []
    for i in range(min(len(parent1), len(parent2))):
        child.append(random.choice([parent1[i], parent2[i]]))
    return child

def mutate(song):
    mutation_rate = 0.2
    const = []
    for i in range(len(song)):
        if random.random() < mutation_rate:
            const.append(random_note())
        else:
            const.append(song[i])
    return const


solutions = [random_song() for _ in range(10000)]
last = []
for i in range(10000):
    ranked_solutions = [[fitness(s), s] for s in solutions]
    ranked_solutions.sort(reverse=True, key=lambda x: x[0])
    if ranked_solutions[0][0] >= 410:
        last = ranked_solutions[0][1]
        break

    best_solutions = ranked_solutions[:100]
    print(f"Best Gen {i} Solution: {best_solutions[0]}")

    new_gen = []
    for _ in range(10000):
        e1, e2 = [e[1] for e in random.choices(best_solutions, k=2)]
        child = mutate(crossover(e1, e2))
        new_gen.append(child)
    solutions = new_gen

player.load(last)
player.save()


