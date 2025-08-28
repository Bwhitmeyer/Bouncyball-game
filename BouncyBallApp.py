from kivy.app import App
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.properties import NumericProperty, ObjectProperty, ReferenceListProperty
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.vector import Vector
from random import randint

# ======= Game Objects =======

class Ball(Widget):
    """A moving ball controlled by velocity and tracks the player's score."""
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x, velocity_y)
    score = NumericProperty(0)

    def move(self):
        """Update ball position based on current velocity."""
        self.pos = Vector(*self.velocity) + self.pos

class Pillar(Widget):
    """An obstacle that moves left across the screen. Can be marked as scoring pillar."""
    velocity_x  = NumericProperty(-3)
    is_scoring = False  # True for bottom pillars used for scoring
    scored = False      # Tracks if the pillar's score has already been counted

    def move(self):
        """Move the pillar left by its velocity."""
        self.x += self.velocity_x

# ======= Main Game Widget =======

class Game(Widget):
    """Handles game logic, updates, spawning pillars, and user input."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ball = ObjectProperty(None)           # The player-controlled ball
        self.interval = 1.5                        # Time between pillar spawns
        self.active_pillars = []                   # List of current pillars
        self.started = False                       # Is the game running?

    def start(self):
        """Show intro instructions and bind spacebar to start/jump."""
        self.instruction_label = Label(
            text="Press space to play",
            font_size=25,
            bold=True,
            size_hint=(None, None)
        )
        # Center the instruction label
        self.instruction_label.pos = (
            self.center_x - self.instruction_label.width / 2,
            self.center_y - self.instruction_label.height / 2
        )
        self.add_widget(self.instruction_label)
        Window.bind(on_keyboard=self.on_keyboard)

    def update(self, dt):
        """Advance the game state: apply gravity, check collisions, and track score."""
        # Gravity effect
        self.ball.velocity_y -= 0.15

        # End game if ball hits top or bottom
        if (self.ball.top >= self.height) or (self.ball.y <= 0):
            self.reset()

        # Move pillars and check for collision, scoring, or off-screen removal
        for pillar in self.active_pillars[:]:
            # Remove from active_pillars if no longer has a parent
            if pillar.parent is None:
                if pillar in self.active_pillars:
                    self.active_pillars.remove(pillar)
                continue

            pillar.move()

            # Ball hits pillar
            if pillar.collide_widget(self.ball):
                self.reset()

            # Score if passing a scoring (bottom) pillar and not already scored
            if getattr(pillar, "is_scoring", False) and not getattr(pillar, "scored", False):
                if pillar.right < self.ball.x:
                    self.ball.score += 1
                    pillar.scored = True  # Prevent double counting

            # Remove pillar if it goes off-screen
            if pillar.right < 0:
                if pillar in self.children:
                    self.remove_widget(pillar)
                if pillar in self.active_pillars:
                    self.active_pillars.remove(pillar)

        # Move the ball
        self.ball.move()

    def reset(self):
        """Reset the game after a loss, show score, and prepare for restart."""
        # Stop game updates and pillar spawning
        Clock.unschedule(self.update)
        Clock.unschedule(self.spawn_pillars)

        # Remove all existing pillars
        for pillar in self.active_pillars:
            if pillar in self.children:
                self.remove_widget(pillar)
        self.active_pillars.clear()

        # Recenter the ball
        self.ball.center_y = self.center_y

        # Switch to loss screen and display score
        app = App.get_running_app()
        loss_screen = app.root.get_screen('loss')
        loss_screen.set_score(self.ball.score)
        app.root.current = 'loss'

        # Reset ball score and game state
        self.ball.score = 0
        self.started = False

    def spawn_pillars(self, dt):
        """Create a pair of pillars with a gap at a random vertical position."""
        pillar_min = 80
        pillar_max = int(self.height - 80)
        gap_size = 130
        pillar_center = randint(pillar_min, pillar_max)
        pillar_width = 30

        # Create bottom pillar (used for scoring)
        bottom_pillar = Pillar(size=(pillar_width, pillar_center - gap_size / 2))
        bottom_pillar.pos = (self.width, 0)
        bottom_pillar.is_scoring = True
        bottom_pillar.scored = False

        # Create top pillar (not used for scoring)
        top_pillar = Pillar(size=(pillar_width, self.height - (pillar_center + gap_size / 2)))
        top_pillar.pos = (self.width, pillar_center + gap_size / 2)
        top_pillar.is_scoring = False
        top_pillar.scored = False

        # Add pillars to UI and tracking list
        self.add_widget(bottom_pillar)
        self.add_widget(top_pillar)
        self.active_pillars.append(bottom_pillar)
        self.active_pillars.append(top_pillar)

    def on_keyboard(self, window, keycode, scancode, codepoint, modifier):
        """Handle spacebar input for jumping and starting the game."""
        if keycode == 32:  # Space key
            if self.started:
                self.ball.velocity_y = 5  # Make the ball jump
            else:
                # Start game loops
                Clock.schedule_interval(self.update, 1.0 / 60.0)
                Clock.schedule_interval(self.spawn_pillars, self.interval)

                # Remove intro instructions
                if hasattr(self, "instruction_label"):
                    self.remove_widget(self.instruction_label)

                self.ball.velocity_y = 5
                self.started = True

# ======= Screens =======

class LossScreen(Screen):
    """Screen shown when the player loses. Displays final score."""
    score = NumericProperty(0)

    def set_score(self, value):
        """Update the score display after loss."""
        self.score = value

class GameScreen(Screen):
    """Main game screen, starts the game when entered."""
    game = ObjectProperty(None)

    def on_enter(self):
        self.game.start()

class HomeScreen(Screen):
    """Optional home screen (empty, can be customized)."""
    pass

# ======= App Entry Point =======

class BouncyBallApp(App):
    """Initializes and runs the Kivy app with screen management."""
    def build(self):
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(HomeScreen(name="home"))
        sm.add_widget(GameScreen(name="game"))
        sm.add_widget(LossScreen(name="loss"))
        return sm

if __name__ == '__main__':
    BouncyBallApp().run()