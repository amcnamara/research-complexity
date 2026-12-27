import Std

namespace FirstSwitch

/-! Index the dyadic levels in increasing order and code labels by
natural numbers with zero denoting no change. The tests below include
the computation of the required label. -/

abbrev Labels := Nat → Nat
abbrev Test := Nat → Labels → Nat

def cut (n : Nat) (v : Labels) : Labels := fun a => if a < n then v a else 0

/-- Every finite-horizon oracle calculation sees only finitely many levels. -/
def FiniteUse (f : Test) : Prop :=
  ∀ a v, ∃ n, a ≤ n ∧ f a v = f a (cut n v)

/-- The local change-of-label requirement with all later levels off. -/
def Stable (f : Test) : Prop :=
  ∀ a k v, a ≤ k → f a (cut (k+1) v) = f a (cut k v)

theorem remove (f : Test) (stable : Stable f) (a n : Nat) (v : Labels) (h : a ≤ n) :
    f a (cut n v) = f a (cut a v) := by
  induction n with
  | zero =>
    have : a = 0 := by omega
    rw [this]
  | succ n ih =>
    by_cases e : a = n+1
    · rw [e]
    have le : a ≤ n := by omega
    rw [stable a n v le, ih le]

theorem earlier (f : Test) (finite : FiniteUse f) (stable : Stable f)
    (a : Nat) (v : Labels) : f a v = f a (cut a v) := by
  obtain ⟨n, h, e⟩ := finite a v
  exact e.trans (remove f stable a n v h)

/-- Solve one more equation using only the preceding labels. -/
def stage (f : Test) : Nat → Labels
  | 0 => fun _ => 0
  | n+1 => fun a => if a = n then f n (stage f n) else stage f n a

def answer (f : Test) : Labels := fun a => f a (stage f a)

theorem initial (f : Test) (n : Nat) : cut n (answer f) = stage f n := by
  induction n with
  | zero => funext i; simp [cut, stage]
  | succ n ih =>
    funext i
    by_cases e : i = n
    · subst i
      simp [cut, stage, answer]
    simp only [stage, if_neg e]
    rw [← ih]
    simp only [cut, show (i < n+1) = (i < n) from propext (by omega)]

theorem consistent (f : Test) (finite : FiniteUse f) (stable : Stable f)
    (a : Nat) : f a (answer f) = answer f a := by
  rw [earlier f finite stable, initial]
  rfl

/-- A later raw activation which cannot affect the earlier tests
    leaves their recursively chosen labels unchanged. -/
theorem frozen (f g : Test) (bound : Nat)
    (eq : ∀ i, i < bound → ∀ v, f i (cut i v) = g i (cut i v)) :
    cut bound (answer f) = cut bound (answer g) := by
  rw [initial, initial]
  induction bound with
  | zero => rfl
  | succ n ih =>
    have prev := ih (fun i hi => eq i (by omega))
    have cur := eq n (by omega) (answer f)
    rw [initial] at cur
    funext i
    rw [stage, stage, cur, prev]

/-- Pairwise distinguishable items require at least that many views. -/
theorem capacity (items views : List Nat) (encode : Nat → Nat)
    (nd : items.Nodup)
    (covered : ∀ i, i ∈ items → encode i ∈ views)
    (unique : ∀ i, i ∈ items → ∀ j, j ∈ items → encode i = encode j → i = j) :
    items.length ≤ views.length := by
  induction items generalizing views with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨no, rest⟩ := List.nodup_cons.mp nd
    have h := covered x (by simp)
    have covers (i : Nat) (hi : i ∈ xs) : encode i ∈ views.erase (encode x) := by
      have ne : encode i ≠ encode x := by
        intro ee
        have ix := unique i (by simp [hi]) x (by simp) ee
        exact no (ix ▸ hi)
      exact (List.mem_erase_of_ne ne).mpr (covered i (by simp [hi]))
    have short := ih (views.erase (encode x)) rest covers
      (fun i hi j hj => unique i (by simp [hi]) j (by simp [hj]))
    rw [List.length_erase_of_mem h] at short
    have pos := List.length_pos_of_mem h
    simp only [List.length_cons]
    omega

/-- Any decoder of all inclusive answers must distinguish the first
    times. Its view can include every accessible short oracle answer.
    The caller's output at an input horizon is common to all activations. -/
theorem required (n b : Nat) (view : Nat → Nat) (ask : Nat → Nat → Bool)
    (cost : ∀ i, i < n → view i < b)
    (accurate : ∀ i j, i < n → j < n → (ask (view i) j = true ↔ i ≤ j)) :
    n ≤ b := by
  have diff (i : Nat) (hi : i < n) (j : Nat) (hj : j < n) (e : view i = view j) :
      i = j := by
    have a := (accurate i i hi hi).mpr (Nat.le_refl i)
    have c := (accurate j j hj hj).mpr (Nat.le_refl j)
    rw [e] at a
    rw [← e] at c
    exact Nat.le_antisymm ((accurate i j hi hj).mp c) ((accurate j i hj hi).mp a)
  have hh := capacity (List.range n) (List.range b) view List.nodup_range
    (by simpa only [List.mem_range] using cost)
    (by simpa only [List.mem_range] using diff)
  simpa only [List.length_range] using hh

theorem collision (q k : Nat) (loss : q < k) (view : Nat → Nat) (ask : Nat → Nat → Bool)
    (cost : ∀ i, i < 2^k → view i < 2^q) :
    ¬ (∀ i j, i < 2^k → j < 2^k → (ask (view i) j = true ↔ i ≤ j)) := by
  intro correct
  have comp := required (2^k) (2^q) view ask cost correct
  have small := Nat.pow_le_pow_right (n := 2) (by decide) (show q+1 ≤ k from loss)
  rw [Nat.pow_succ] at small
  have pos : 0 < 2^q := Nat.pow_pos (by decide)
  omega

#print axioms earlier
#print axioms consistent
#print axioms frozen
#print axioms capacity
#print axioms collision
end FirstSwitch
