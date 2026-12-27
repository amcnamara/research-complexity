import Std

namespace Radius

variable {X Y W : Type}

-- d is distance to the selected roots. We only use these properties.
structure Levels (E : X → X → Prop) (d : X → Nat) : Prop where
  simple : ∀ x, ¬ E x x
  bound : ∀ x y, E x y → d x ≤ d y + 1
  down : ∀ x, 0 < d x → ∃ y, E x y ∧ d x = d y + 1

-- An arbitrary existential test of the two old labels and the two pair bits.
abbrev Test (W : Type) := W → W → Prop → Prop → Prop

def hit (E : X → X → Prop) (w : X → W) (x : X) (p : Test W) :=
  ∃ a, p (w x) (w a) (x = a) (E x a)

variable {E : X → X → Prop} {d : X → Nat}

theorem moveTarget (h : Levels E d) {w : X → W} {b : Nat}
    (same : ∀ x y, b < d x → b < d y → w x = w y)
    {x y : X} (hx : b+2 < d x) (hy : b+2 < d y) (a : X) :
    ∃ c, w a = w c ∧ (x = a ↔ y = c) ∧ (E x a ↔ E y c) := by
  by_cases ha : d a ≤ b
  · have nx : ¬ E x a := fun e => by have := h.bound x a e; omega
    have ny : ¬ E y a := fun e => by have := h.bound y a e; omega
    have xx : x ≠ a := fun e => by subst a; omega
    have yy : y ≠ a := fun e => by subst a; omega
    exact ⟨a, rfl, iff_of_false xx yy, iff_of_false nx ny⟩
  by_cases eq : x = a
  · subst a
    exact ⟨y, same x y (by omega) (by omega), iff_of_true rfl rfl, iff_of_false (h.simple x) (h.simple y)⟩
  obtain ⟨v, ev, hv⟩ := h.down y (by omega)
  by_cases e : E x a
  · have nv : y ≠ v := fun f => by subst v; omega
    exact ⟨v, same a v (by omega) (by omega), iff_of_false eq nv, iff_of_true e ev⟩
  obtain ⟨z, _, hz⟩ := h.down v (by omega)
  have nz : y ≠ z := fun f => by subst z; omega
  have ne : ¬ E y z := fun f => by have := h.bound y z f; omega
  exact ⟨z, same a z (by omega) (by omega), iff_of_false eq nz, iff_of_false e ne⟩

theorem far (h : Levels E d) (w : Nat → X → W)
    (base : ∀ x y, 0 < d x → 0 < d y → w 0 x = w 0 y)
    (step : ∀ n x y, w n x = w n y → hit E (w n) x = hit E (w n) y →
        w (n+1) x = w (n+1) y) (n : Nat) :
    ∀ x y, 2*n < d x → 2*n < d y → w n x = w n y := by
  induction n with
  | zero => simpa using base
  | succ n ih =>
    have transfer (x y : X) (hx : 2*(n+1) < d x) (hy : 2*(n+1) < d y)
        (p : Test W) : hit E (w n) x p → hit E (w n) y p := by
      rintro ⟨a, ha⟩
      obtain ⟨c, ac, e, f⟩ := moveTarget (x := x) (y := y) h ih
        (by omega) (by omega) a
      refine ⟨c, ?_⟩
      rwa [ih x y (by omega) (by omega), ac, propext e, propext f] at ha
    intro x y hx hy
    apply step n x y (ih x y (by omega) (by omega))
    funext p
    exact propext ⟨transfer x y hx hy p, transfer y x hy hx p⟩

theorem atLevel (h : Levels E d) (x : X) (t : Nat) (le : t ≤ d x) :
    ∃ y, d y = t := by
  by_cases e : d x = t
  · exact ⟨x, e⟩
  obtain ⟨y, _, hy⟩ := h.down x (by omega)
  exact atLevel h y t (by omega)
termination_by d x
decreasing_by omega

inductive Walk (J : Y → Y → Prop) : Nat → Y → Y → Prop where
  | refl (x : Y) : Walk J 0 x x
  | cons {x y z n} (edge : J x y) (tail : Walk J n y z) : Walk J (n+1) x z

def Near (J : Y → Y → Prop) (r : Nat) (x y : Y) :=
  ∃ n, n ≤ r ∧ Walk J n x y

def Reach (J : Y → Y → Prop) (x y : Y) := ∃ n, Walk J n x y

variable {J : Y → Y → Prop} {x y z : Y} {m n : Nat}

theorem Walk.append (a : Walk J m x y) (b : Walk J n y z) : Walk J (m+n) x z := by
  induction a with
  | refl => simpa using b
  | cons e _ ih =>
    simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using Walk.cons e (ih b)

theorem Walk.rev (sym : ∀ x y, J x y → J y x) (a : Walk J n x y) : Walk J n y x := by
  induction a with
  | refl => exact .refl _
  | cons e _ ih => exact ih.append (.cons (sym _ _ e) (.refl _))

theorem Near.trans (a : Near J m x y) (b : Near J n y z) : Near J (m+n) x z := by
  obtain ⟨i, hi, ai⟩ := a
  obtain ⟨j, hj, bj⟩ := b
  exact ⟨i+j, by omega, ai.append bj⟩

theorem Near.weaken (a : Near J m x y) (le : m ≤ n) : Near J n x y := by
  obtain ⟨i, hi, ai⟩ := a
  exact ⟨i, by omega, ai⟩

theorem Reach.trans (a : Reach J x y) (b : Reach J y z) : Reach J x z := by
  obtain ⟨i, ai⟩ := a
  obtain ⟨j, bj⟩ := b
  exact ⟨i+j, ai.append bj⟩

theorem Near.reach (a : Near J m x y) : Reach J x y := by
  obtain ⟨i, _, ai⟩ := a
  exact ⟨i, ai⟩

-- K keeps named points and vertices with active word. f is only used on K.
-- The codomain can include words from other realizations.
structure Projection (E : X → X → Prop) (d : X → Nat) (K : X → Prop)
    (f : X → Y) (J : Y → Y → Prop) (Z : Y → Prop) : Prop where
  root : ∀ x, d x = 0 → K x ∧ Z (f x)
  link : ∀ x y, K x → K y → E x y → Near J 1 (f x) (f y)
  isolated : ∀ x y, ¬K x → E x y → K y
  bridge : ∀ x y z, K x → ¬K y → K z → E x y → E y z → Near J 1 (f x) (f z)

variable {K : X → Prop} {f : X → Y} {Z : Y → Prop}

theorem project (h : Levels E d) (p : Projection E d K f J Z)
    (a : X) (ka : K a) : ∃ z, Z z ∧ Near J (d a) (f a) z := by
  by_cases da : d a = 0
  · exact ⟨f a, (p.root a da).2, 0, Nat.zero_le _, .refl _⟩
  obtain ⟨b, e, db⟩ := h.down a (by omega)
  by_cases kb : K b
  · obtain ⟨z, hz, l⟩ := project h p b kb
    exact ⟨z, hz, ((p.link a b ka kb e).trans l).weaken (by omega)⟩
  have pos : 0 < d b := Nat.pos_of_ne_zero fun eq => kb (p.root b eq).1
  obtain ⟨c, g, dc⟩ := h.down b pos
  have kc := p.isolated b c kb g
  obtain ⟨z, hz, l⟩ := project h p c kc
  exact ⟨z, hz, ((p.bridge a b c ka kb kc e g).trans l).weaken (by omega)⟩
termination_by d a
decreasing_by all_goals omega

theorem radius (h : Levels E d) (p : Projection E d K f J Z)
    (w : Nat → X → W)
    (base : ∀ x y, 0 < d x → 0 < d y → w 0 x = w 0 y)
    (step : ∀ n x y, w n x = w n y → hit E (w n) x = hit E (w n) y →
        w (n+1) x = w (n+1) y) (q : Nat)
    (ident : ∀ a b, K a → w q a = w q b → K b ∧ f a = f b)
    (a : X) (ka : K a) : ∃ z, Z z ∧ Near J (2*q+1) (f a) z := by
  by_cases da : d a ≤ 2*q+1
  · obtain ⟨z, hz, l⟩ := project h p a ka
    exact ⟨z, hz, l.weaken da⟩
  obtain ⟨b, db⟩ := atLevel h a (2*q+1) (by omega)
  have eq := far h w base step q a b (by omega) (by omega)
  obtain ⟨kb, ab⟩ := ident a b ka eq
  rw [ab, ← db]
  exact project h p b kb

def Cover (J : Y → Y → Prop) (Z : Y → Prop) (r : Nat) :=
  ∀ x, ∃ y, Z y ∧ Near J r x y

def CutTest (J : Y → Y → Prop) (Z : Y → Prop) (r : Nat) :=
  ∀ P : Y → Prop, (∃ a, Z a ∧ P a) → (∃ b, Z b ∧ ¬P b) →
    ∃ a b, Z a ∧ Z b ∧ P a ∧ ¬P b ∧ Near J (2*r+1) a b

variable {r : Nat}

theorem cross (sym : ∀ a b, J a b → J b a) (cov : Cover J Z r)
    (P : Y → Prop) (w : Walk J n x y) (hy : Z y) (py : ¬P y)
    (a : Y) (ha : Z a) (pa : P a) (l : Near J r x a) :
    ∃ b c, Z b ∧ Z c ∧ P b ∧ ¬P c ∧ Near J (2*r+1) b c := by
  induction w generalizing a with
  | refl x =>
    obtain ⟨i, hi, li⟩ := l
    exact ⟨a, x, ha, hy, pa, py, i, by omega, li.rev sym⟩
  | @cons x v y m e _ ih =>
    obtain ⟨b, hb, lb⟩ := cov v
    by_cases pb : P b
    · exact ih hy py b hb pb lb
    obtain ⟨i, hi, li⟩ := l
    obtain ⟨j, hj, lj⟩ := lb
    exact ⟨a, b, ha, hb, pa, pb, i+(j+1), by omega, (li.rev sym).append (.cons e lj)⟩

theorem cuts (sym : ∀ a b, J a b → J b a) (cov : Cover J Z r) :
    CutTest J Z r ↔ ∀ a b, Reach J a b := by
  constructor
  · intro cut a b
    obtain ⟨x, hx, ax⟩ := cov a
    obtain ⟨y, hy, i, _, byWalk⟩ := cov b
    have ay : Reach J a y := by
      apply Classical.byContradiction
      intro bad
      obtain ⟨u, v, _, _, au, nv, uv⟩ :=
        cut (Reach J a) ⟨x, hx, ax.reach⟩ ⟨y, hy, bad⟩
      exact nv (au.trans uv.reach)
    exact ay.trans ⟨i, byWalk.rev sym⟩
  · rintro con P ⟨x, hx, px⟩ ⟨y, hy, py⟩
    obtain ⟨i, w⟩ := con x y
    exact cross sym cov P w hy py x hx px ⟨0, Nat.zero_le _, .refl _⟩

#print axioms far
#print axioms project
#print axioms radius
#print axioms cuts

end Radius
