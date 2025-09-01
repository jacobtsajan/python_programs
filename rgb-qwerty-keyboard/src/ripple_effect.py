from PyQt5.QtGui import QColor

class RippleEffect:
    def __init__(self):
        self.ripples = []

    def create_ripple(self, key_position):
        ripple = {
            'position': key_position,
            'size': 0,
            'max_size': 9999999999999999999,  # Adjust for visible ripple size
            'color': (255, 0, 0)  # Initial color (red, but will animate)
        }
        self.ripples.append(ripple)

    def update_ripples(self):
        # Make a copy of the list to avoid modifying it while iterating
        for ripple in self.ripples[:]:
            ripple['size'] += 2  # Speed of ripple expansion
            if ripple['size'] > ripple['max_size']:
                self.ripples.remove(ripple)

    def draw_ripples(self, painter):
        for ripple in self.ripples:
            # Animate color: red to blue as the ripple grows
            progress = ripple['size'] / ripple['max_size']
            r = int(255 * (1 - progress))
            g = 0
            b = int(255 * progress)
            alpha = max(0, 200 - int(ripple['size'] * 3))  # Fade out as it grows
            painter.setBrush(QColor(r, g, b, alpha))
            painter.setPen(QColor(r, g, b, alpha))
            x, y = ripple['position']
            painter.drawEllipse(x - ripple['size'], y - ripple['size'], ripple['size'] * 2, ripple['size'] * 2)