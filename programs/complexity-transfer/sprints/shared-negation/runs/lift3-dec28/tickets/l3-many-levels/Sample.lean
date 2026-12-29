import Mathlib.Data.Nat.Basic

namespace Sample

-- f incorporates the fixed start of one padding interval.
def window (f : ℕ → Bool) (g : ℕ) : ℕ → ℕ
  | 0 => 0
  | n+1 => (f g).toNat + window f (g+1) n

theorem small (f : ℕ → Bool) (g n : ℕ) : window f g n ≤ n := by
  induction n generalizing g with
  | zero => simp [window]
  | succ n ih =>
    rw [window]
    have := ih (g+1)
    cases f g <;> simp <;> omega

theorem longer (f : ℕ → Bool) (g n : ℕ) :
    window f g n ≤ window f g (n+1) := by
  induction n generalizing g with
  | zero => simp [window]
  | succ n ih =>
    rw [window, window]
    exact Nat.add_le_add_left (ih _) _

theorem sliding (f : ℕ → Bool) {g g' : ℕ} (le : g ≤ g') (n : ℕ) :
    g + window f g n ≤ g' + window f g' n := by
  induction g', le using Nat.le_induction with
  | base => exact le_rfl
  | succ m _ ih =>
    apply Nat.le_trans ih
    have h := longer f m n
    rw [window] at h
    cases he : f m <;> simp [he] at h <;> omega

def bonus (f : ℕ → ℕ → Bool) (n g l u : ℕ) :=
  if l = u then window (f l) g n else 0

def biased (f : ℕ → ℕ → Bool) (n g l u : ℕ) :=
  g + n * (l+u) + bonus f n g l u

theorem table (f : ℕ → ℕ → Bool) {n g g' l l' u u' : ℕ}
    (hg : g ≤ g') (hl : l ≤ l') (hu : u ≤ u') :
    biased f n g l u ≤ biased f n g' l' u' := by
  unfold biased bonus
  by_cases h : l+u = l'+u'
  · have a : l = l' := by omega
    have b : u = u' := by omega
    subst l' u'
    split
    · have := sliding (f l) hg n
      omega
    · omega
  · have inc : n * (l+u) + n ≤ n * (l'+u') := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left _ (by omega)
    have := small (f l) g n
    split <;> split <;> omega

theorem gap {loss good count size changes : ℕ}
    (cover : loss ≤ good + size * count)
    (budget : count ≤ changes) (short : 2 * (size * changes) ≤ loss) :
    (loss+1) / 2 ≤ good := by
  have := Nat.mul_le_mul_left size budget
  omega

theorem decode {x y step : ℕ} (h : 0 < step)
    (cases : x = y ∨ y + step ≤ x) :
    (y / step + 1) * step ≤ x ↔ y + step ≤ x := by
  constructor
  · intro t
    rcases cases with eq | yes
    · rw [eq] at t
      have := (Nat.le_div_iff_mul_le h).mpr t
      omega
    · exact yes
  · intro hi
    rw [Nat.succ_mul]
    exact Nat.le_trans (Nat.add_le_add_right (Nat.div_mul_le_self y step) step) hi

#print axioms table
#print axioms gap
#print axioms decode
end Sample

namespace Sample

def drops (f : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => drops f n + if f n && !f (n+1) then 1 else 0

theorem up (f : ℕ → Bool) {l u : ℕ} (h : l ≤ u) :
    drops f l ≤ drops f u ∧ drops f l + (f l).toNat ≤ drops f u + (f u).toNat := by
  induction u, h using Nat.le_induction with
  | base => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | succ i _ ih =>
    rw [drops]
    cases hi : f i <;> cases hj : f (i+1) <;>
      simp [hi,hj] at * <;> omega

def top (f : ℕ → Bool) (l u : ℕ) :=
  max (drops f u) (drops f l + (f l).toNat)

theorem order (f : ℕ → Bool) {l l' u u' : ℕ} (a : l ≤ l') (b : u ≤ u') :
    top f l u ≤ top f l' u' := by
  have := (up f a).2
  have := And.intro this (up f b).1
  unfold top
  omega

theorem reject (f : ℕ → Bool) {l u b : ℕ} (a : l ≤ b) (c : b ≤ u)
    (zero : f b = false) : top f l u = drops f u := by
  have s := (up f a).2
  have h := (up f c).1
  rw [zero] at s
  unfold top
  simp at s
  omega

theorem accept (f : ℕ → Bool) {b : ℕ} (one : f b = true) :
    top f b b = drops f b + 1 := by
  unfold top
  rw [one]
  simp

#print axioms up
#print axioms order
#print axioms reject
#print axioms accept
end Sample
