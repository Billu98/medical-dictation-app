"""Generate a demo German medical dictation audio file for testing."""

from gtts import gTTS

DEMO_TEXT = """\
Patientin, Frau Müller, 54 Jahre alt, stellte sich heute mit starken \
Kopfschmerzen und Schwindel vor. Die Beschwerden bestehen seit drei Tagen \
und haben sich zunehmend verschlechtert. Die Patientin berichtet außerdem \
über Übelkeit und gelegentliches Erbrechen. \
Bei der körperlichen Untersuchung zeigt sich ein erhöhter Blutdruck von \
160 zu 95 Millimeter Quecksilbersäule. Die neurologische Untersuchung ist \
unauffällig. Keine Nackensteifigkeit. Pupillen isokor und lichtreagibel. \
Diagnose: Verdacht auf hypertensive Krise. \
Weiteres Vorgehen: Blutentnahme zur Bestimmung von Blutbild, \
Elektrolyten und Nierenwerten. EKG und gegebenenfalls CT des Schädels \
zum Ausschluss einer intrakraniellen Pathologie. \
Medikamentöse Einstellung mit Amlodipin 5 Milligramm einmal täglich. \
Wiedervorstellung in einer Woche zur Blutdruckkontrolle.\
"""

if __name__ == "__main__":
    tts = gTTS(text=DEMO_TEXT, lang="de")
    tts.save("demo_dictation.mp3")
    print("Created: demo_dictation.mp3")
