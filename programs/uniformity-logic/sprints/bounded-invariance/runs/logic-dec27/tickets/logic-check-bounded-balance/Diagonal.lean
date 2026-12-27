import Std

namespace Uncut

variable {V : Type}

/-- A coordinate can be recovered by walking back to a start. Two
    sequences may begin at different vertices in the same marked set. -/
theorem recover {f : V → V} (cancel : ∀ x y, f x = f y → x = y)
    {mark : V → Prop} {x y : Nat → V}
    (sx : ∀ k, x (k+1) = f (x k)) (sy : ∀ k, y (k+1) = f (y k))
    {i j : Nat}
    (ax : ∀ k, k ≤ i → (mark (x k) ↔ k = 0))
    (ay : ∀ k, k ≤ j → (mark (y k) ↔ k = 0))
    (eq : x i = y j) : i = j ∧ x 0 = y 0 := by
  induction i generalizing j with
  | zero =>
    have m := (ax 0 (by omega)).mpr rfl
    rw [eq] at m
    have z := (ay j (Nat.le_refl _)).mp m
    subst j
    exact ⟨rfl, eq⟩
  | succ i ih =>
    cases j with
    | zero =>
      have m := (ay 0 (Nat.le_refl _)).mpr rfl
      rw [← eq] at m
      have := (ax (i+1) (Nat.le_refl _)).mp m
      omega
    | succ j =>
      rw [sx, sy] at eq
      obtain ⟨e,h⟩ := ih (fun k hk => ax k (by omega)) (j := j)
        (fun k hk => ay k (by omega)) (cancel _ _ eq)
      exact ⟨congrArg Nat.succ e, h⟩

/-- 'atCell i j' is obtained by the two walks from a corner. The
    coordinate laws are available by commutation, including across
    seams. The mark conditions only refer to the chosen rectangle.
    Width and height are w+1 and t+1. -/
theorem noFold {h v : V → V} {X Y : V → Prop} {atCell : Nat → Nat → V}
    (ch : ∀ a b, h a = h b → a = b) (cv : ∀ a b, v a = v b → a = b)
    (hor : ∀ i j, atCell (i+1) j = h (atCell i j))
    (ver : ∀ i j, atCell i (j+1) = v (atCell i j))
    {w t : Nat}
    (columns : ∀ i j, i ≤ w → j ≤ t → (X (atCell i j) ↔ i = 0))
    (rows : ∀ i j, i ≤ w → j ≤ t → (Y (atCell i j) ↔ j = 0))
    {i j a b : Nat} (iw : i ≤ w) (jt : j ≤ t) (aw : a ≤ w) (bt : b ≤ t)
    (eq : atCell i j = atCell a b) : i = a ∧ j = b := by
  have first := recover ch (x := fun k => atCell k j) (y := fun k => atCell k b)
    (mark := X) (i := i) (j := a) (fun k => hor k j) (fun k => hor k b)
    (fun k hk => columns k j (by omega) jt) (fun k hk => columns k b (by omega) bt) eq
  have second := recover cv (x := atCell 0) (y := atCell 0)
    (mark := Y) (i := j) (j := b) (ver 0) (ver 0)
    (fun k hk => rows 0 k (by omega) (by omega))
    (fun k hk => rows 0 k (by omega) (by omega)) first.2
  exact ⟨first.1, second.1⟩

def step (x y : Int) : Prop :=
  (x = -1 ∧ (y = -1 ∨ y = 0)) ∨ (x = 0 ∧ y = 1) ∨ (x = 1 ∧ y = 1)

/-- A zero in one corner of an uncut unit square forces a zero
    diagonally opposite. -/
theorem advance {a b c d : Int} (z : a = 0)
    (ab : step a b) (ac : step (-a) (-c)) (cd : step c d)
    (bd : step (-b) (-d)) : d = 0 := by
  unfold step at *
  omega

structure Signs (s : Nat → Nat → Int) (w t : Nat) : Prop where
  left : ∀ j, j ≤ t → s 0 j ≤ 0
  right : ∀ j, j ≤ t → 0 ≤ s w j
  first : ∀ i, i ≤ w → 0 ≤ s i 0
  last : ∀ i, i ≤ w → s i t ≤ 0
  hor : ∀ i j, i < w → j ≤ t → step (s i j) (s (i+1) j)
  ver : ∀ i j, i ≤ w → j < t → step (-s i j) (-s i (j+1))

variable {s : Nat → Nat → Int} {w t : Nat}

theorem diagonal (valid : Signs s w t) (i : Nat) (iw : i ≤ w) (it : i ≤ t) :
    s i i = 0 := by
  induction i with
  | zero =>
    have := valid.left 0 (by omega)
    have := valid.first 0 (by omega)
    omega
  | succ i ih =>
    exact advance (ih (by omega) (by omega)) (valid.hor i i iw (by omega))
      (valid.ver i i (by omega) it) (valid.hor i (i+1) iw it)
      (valid.ver (i+1) i iw it)

/-- Either stop at the same time or the next symbol contradicts a
    boundary rule. This also covers a singleton side. -/
theorem square (valid : Signs s w t) : w = t := by
  by_cases short : w < t
  · have z := diagonal valid w (Nat.le_refl _) (by omega)
    have down := valid.ver w w (Nat.le_refl _) short
    have stop := valid.right (w+1) short
    unfold step at down
    omega
  by_cases wide : t < w
  · have z := diagonal valid t (by omega) (Nat.le_refl _)
    have next := valid.hor t t wide (Nat.le_refl _)
    have stop := valid.last (t+1) wide
    unfold step at next
    omega
  omega

#print axioms recover
#print axioms noFold
#print axioms advance
#print axioms diagonal
#print axioms square
end Uncut
