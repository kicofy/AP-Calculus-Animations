from __future__ import annotations

import numpy as np
from manim import *


class LimitCompositionScene(Scene):
    def construct(self) -> None:
        # Axes for f (left) and g (right)
        axes_f = Axes(
            x_range=[-4, 4, 1],
            y_range=[0, 3, 1],
            x_length=5.5,
            y_length=3.5,
            axis_config={"include_numbers": False, "font_size": 28},
            tips=False,
        ).to_edge(LEFT, buff=0.6).shift(DOWN * 0.3)
        axes_g = Axes(
            x_range=[0, 3.5, 0.5],
            y_range=[-3, 3, 1],
            x_length=5.5,
            y_length=3.5,
            axis_config={"include_numbers": False, "font_size": 28},
            tips=False,
        ).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)

        x_label_f = axes_f.get_x_axis_label(Text("x"))
        y_label_f = axes_f.get_y_axis_label(Text("y"))
        x_label_g = axes_g.get_x_axis_label(Text("x"))
        y_label_g = axes_g.get_y_axis_label(Text("y"))

        title = MathTex(r"\text{Composition near a jump: } f(x) \to 2^{-} \Rightarrow g(f(x)) \text{ uses left limit}", font_size=36).to_edge(UP)
        title.set_z_index(10)

        # Show both axes immediately, but only animate on f-side initially
        self.play(
            FadeIn(title, shift=DOWN),
            Create(axes_f), FadeIn(x_label_f), FadeIn(y_label_f),
            Create(axes_g), FadeIn(x_label_g), FadeIn(y_label_g),
        )
        self.wait(0.2)

        # f(x)
        def f_func(x: float) -> float:
            return 2.0 - 0.9 * np.sqrt(np.abs(x)) / (1 + 0.2 * np.abs(x))

        f_graph = axes_f.plot(f_func, x_range=[-3.8, 3.8], color=YELLOW)
        limit_open = Dot(axes_f.c2p(0.0, 2.0), color=YELLOW, radius=0.06, stroke_width=3, fill_opacity=0.0)
        f_label = MathTex(r"f(x)", font_size=28, color=YELLOW).next_to(f_graph, UL, buff=0.2)
        self.play(Create(f_graph), FadeIn(limit_open), FadeIn(f_label))
        self.wait(0.2)

        # g(x) static drawings (no dynamic mapping yet)
        g_left = axes_g.plot(lambda x: 1.0, x_range=[0.2, 2.0], color=BLUE_C)
        g_right = axes_g.plot(lambda x: 2.0, x_range=[2.0, 3.3], color=BLUE_C).set_stroke(color=GRAY_B, opacity=0.35)
        g_left_hole = Dot(axes_g.c2p(2.0, 1.0), color=BLUE_C, radius=0.06, fill_opacity=0, stroke_width=3)
        g_right_hole = Dot(axes_g.c2p(2.0, 2.0), color=GRAY_B, radius=0.06, fill_opacity=0, stroke_width=3)
        g_label = MathTex(r"g(x)", font_size=28, color=BLUE_C).next_to(g_right, UR, buff=0.2)
        barrier = DashedLine(axes_g.c2p(2.0, -3.0), axes_g.c2p(2.0, 3.0), color=GRAY_C, dash_length=0.09)
        shade = Polygon(axes_g.c2p(0.0, -3.0), axes_g.c2p(2.0, -3.0), axes_g.c2p(2.0, 3.0), axes_g.c2p(0.0, 3.0), color=GRAY_E, stroke_width=0, fill_color=GRAY_E, fill_opacity=0.10)
        shade.set_z_index(-1)
        barrier_label = MathTex(r"x=2", font_size=26, color=GRAY_C).next_to(barrier, UP, buff=0.05)
        self.play(Create(g_left), Create(g_right), FadeIn(g_left_hole), FadeIn(g_right_hole), FadeIn(g_label), FadeIn(shade), Create(barrier), FadeIn(barrier_label))
        self.wait(0.2)

        # PHASE 1 emphasis (f is primary): lower opacity on g-side
        self.play(
            axes_g.animate.set_opacity(0.25), x_label_g.animate.set_opacity(0.25), y_label_g.animate.set_opacity(0.25),
            g_left.animate.set_opacity(0.25), g_right.animate.set_opacity(0.15), g_left_hole.animate.set_opacity(0.15), g_right_hole.animate.set_opacity(0.15), g_label.animate.set_opacity(0.25),
            barrier.animate.set_opacity(0.2), shade.animate.set_opacity(0.08), barrier_label.animate.set_opacity(0.25),
        )

        # Trackers and lines on f
        t = ValueTracker(-0.25)
        red_dot = always_redraw(lambda: Dot(axes_f.c2p(t.get_value(), f_func(t.get_value())), color=RED, radius=0.06))
        red_y_line = always_redraw(lambda: Line(axes_f.c2p(-3.8, f_func(t.get_value())), axes_f.c2p(3.8, f_func(t.get_value())), color=RED, stroke_width=3))

        # Vertical mapping line (kept hidden until rotation stage)
        def gf_mapping_line() -> Line:
            x_on_g = float(f_func(t.get_value()))
            x_on_g = max(0.0, min(3.3, x_on_g))
            y_int = t.get_value()
            y_bottom = min(y_int, -3.0)
            y_top = 3.0
            return Line(axes_g.c2p(x_on_g, y_bottom), axes_g.c2p(x_on_g, y_top), color=RED, stroke_width=3)
        vert_line = always_redraw(gf_mapping_line)
        vert_line.set_opacity(0.0)

        # Step 1
        step1 = MathTex(r"\text{Step 1: } x\to 0,\ f(x)\nearrow 2^{-}", font_size=32).to_edge(UP).shift(DOWN * 0.6)
        self.play(FadeIn(red_dot), FadeIn(red_y_line))
        self.play(FadeIn(step1))
        self.play(t.animate.set_value(-0.25), run_time=0.2)
        for i in range(3):
            self.play(t.animate.set_value(0.25), run_time=2.6, rate_func=rate_functions.ease_in_out_sine)
            self.wait(0.3)
            if i < 2:
                self.play(t.animate.set_value(-0.25), run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(step1))

        # Rotate and attach f to g
        f_copy = f_graph.copy().set_stroke(GRAY_B, width=2)
        f_copy_label = MathTex(r"\text{rotated } f", font_size=26, color=GRAY_B).next_to(axes_g, RIGHT, buff=0.1)
        self.add_foreground_mobjects(f_copy_label)
        f_swapped = ParametricFunction(lambda s: axes_g.c2p(f_func(s), s), t_range=[-3.0, 3.0], color=GRAY_B, stroke_width=2)
        self.play(f_copy.animate.move_to(axes_g.get_origin() + LEFT * 2.0).set_opacity(0.8))
        self.play(Rotate(f_copy, angle=-PI / 2), run_time=1.2)
        self.play(Transform(f_copy, f_swapped), FadeIn(f_copy_label), run_time=1.0)

        # PHASE 2 emphasis (mapping is primary): raise g-left and mapping, lower f-curve
        self.play(
            axes_g.animate.set_opacity(0.8), x_label_g.animate.set_opacity(0.8), y_label_g.animate.set_opacity(0.8),
            g_left.animate.set_opacity(1.0), g_right.animate.set_opacity(0.2), g_left_hole.animate.set_opacity(0.8), g_right_hole.animate.set_opacity(0.2), g_label.animate.set_opacity(0.8),
            barrier.animate.set_opacity(0.6), shade.animate.set_opacity(0.2), barrier_label.animate.set_opacity(0.6),
            f_graph.animate.set_opacity(0.6), limit_open.animate.set_opacity(0.6),
            vert_line.animate.set_opacity(1.0),
        )
        self.wait(0.2)

        # Intersection and badge (now start g-side dynamics)
        rotated_intersection = always_redraw(lambda: Dot(axes_g.c2p(f_func(t.get_value()), t.get_value()), color=ORANGE, radius=0.06))
        def badge_group() -> VGroup:
            bg = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.6, stroke_width=0, fill_opacity=0.6, fill_color=BLACK)
            txt = MathTex(r"x<2\ \text{only}", font_size=26)
            badge = VGroup(bg, txt)
            x_on_g = min(f_func(t.get_value()), 1.95)
            badge.move_to(axes_g.c2p(x_on_g, 2.7))
            return badge
        xlt2_badge = always_redraw(badge_group)
        rotated_intersection.set_opacity(0.0)
        xlt2_badge.set_opacity(0.0)
        self.play(FadeIn(rotated_intersection), FadeIn(xlt2_badge))

        # Blue point for g(f(x)) now
        def g_value_at(x_input: float) -> float:
            if x_input < 2.0 - 1e-6:
                return 1.0
            elif x_input > 2.0 + 1e-6:
                return 2.0
            else:
                return 1.5
        blue_point = always_redraw(lambda: Dot(axes_g.c2p(f_func(t.get_value()), g_value_at(f_func(t.get_value()))), color=BLUE, radius=0.06))
        self.add(blue_point)

        # Step 2 and 3
        step2 = MathTex(r"\text{Step 2: Map } y=f(x)\ \Rightarrow\ x=f(x) \text{ on } g", font_size=32).to_edge(UP).shift(DOWN * 0.6)
        self.play(FadeIn(step2))
        for _ in range(3):
            self.play(t.animate.set_value(-0.25), run_time=0.6, rate_func=rate_functions.ease_in_out_sine)
            self.play(t.animate.set_value(0.25), run_time=2.2, rate_func=rate_functions.ease_in_out_sine)
            self.wait(0.3)
        self.play(FadeOut(step2))

        # PHASE 3 emphasis (left-limit is primary)
        highlight_left = SurroundingRectangle(VGroup(g_left, shade), color=YELLOW, buff=0.1)
        step3 = MathTex(r"\text{Step 3: } f(x)<2\Rightarrow x<2\ \Rightarrow\ g(f(x))=\lim_{x\to 2^-}g(x)=1", font_size=32).to_edge(UP).shift(DOWN * 0.6)
        self.play(
            FadeIn(step3), Create(highlight_left),
            f_graph.animate.set_opacity(0.2), limit_open.animate.set_opacity(0.2),
            vert_line.animate.set_opacity(0.6), rotated_intersection.animate.set_opacity(0.6), xlt2_badge.animate.set_opacity(0.6),
            barrier.animate.set_opacity(0.9), shade.animate.set_opacity(0.35), g_left.animate.set_opacity(1.0), g_right.animate.set_opacity(0.2),
        )
        self.wait(0.8)

        conclusion = MathTex(r"\therefore\ g(f(x))\to g(2^-) = 1\ \text{ as }\ f(x)\to 2^-.", font_size=34).to_edge(DOWN)
        self.add_foreground_mobjects(conclusion)
        self.play(Write(conclusion))
        self.wait(1.2)
        self.play(FadeOut(step3), FadeOut(highlight_left))
        self.wait(0.3)