import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexPruning

/-- Unfold a wire for values only. Occurrences of one physical maximum
    have the same label in J. A discarded coordinate is represented by nil. -/
inductive Wire (I J : Type)
| nil
| var (i : I)
| add (p q : Wire I J)
| cmp (j : J) (p q : Wire I J)

namespace Wire
variable {I J : Type} [DecidableEq I]

def prune (b : J → Option Bool) : Wire I J → Wire I J
| nil => nil
| var i => var i
| add p q => add (prune b p) (prune b q)
| cmp j p q =>
  match b j with
  | none => cmp j (prune b p) (prune b q)
  | some true => prune b p
  | some false => prune b q

def val (w : I → ℝ) : Wire I J → ℝ
| nil => 0
| var i => w i
| add p q => val w p + val w q
| cmp _ p q => max (val w p) (val w q)

def vars : Wire I J → Finset I
| nil => ∅
| var i => {i}
| add p q => vars p ∪ vars q
| cmp _ p q => vars p ∪ vars q

def twice : ℕ → ℝ → ℝ
| 0, x => x
| d + 1, x => twice d x + twice d x

theorem chain (d : ℕ) (x : ℝ) : twice d x = 2^d * x := by
  induction d with
  | zero => simp [twice]
  | succ d ih => rw [twice, ih, pow_succ]; ring

omit [DecidableEq I] in
theorem scale (g : Wire I J) (w : I → ℝ) (d : ℕ) :
    val (fun i => twice d (w i)) g = 2^d * val w g := by
  induction g with
  | nil => simp [val]
  | var i => exact chain d (w i)
  | add p q hp hq => simp only [val, hp, hq, mul_add]
  | cmp j p q hp hq =>
    simp only [val, hp, hq]
    exact (mul_max_of_nonneg _ _ (by positivity : (0:ℝ) ≤ 2^d)).symm

/-- An exposed face has positive width in coordinate i precisely when
    this support function test holds. The geometric identification is external. -/
def bump (w : I → ℝ) (i : I) (t : ℝ) := fun j => if j = i then w j + t else w j

def jump (f : (I → ℝ) → ℝ) (w : I → ℝ) (i : I) :=
  ∀ t : ℝ, 0 < t → 2 * f w < f (bump w i t) + f (bump w i (-t))

theorem jump_scale (g : Wire I J) (b : J → Option Bool) (w : I → ℝ) (i : I) (d : ℕ) :
    jump (fun u => val (fun j => twice d (u j)) (prune b g)) w i ↔
      jump (fun u => val u (prune b g)) w i := by
  have h : (0:ℝ) < 2^d := by positivity
  unfold jump
  simp only [scale, ← mul_add, mul_left_comm (2:ℝ) ((2:ℝ)^d), mul_lt_mul_left h]

theorem insensitive (g : Wire I J) (w : I → ℝ) (i : I) (t : ℝ) (h : i ∉ vars g) :
    val (bump w i t) g = val w g := by
  induction g with
  | nil => rfl
  | var j =>
    have hj : j ≠ i := Ne.symm (by simpa [vars] using h)
    simp [val, bump, hj]
  | add p q hp hq =>
    simp only [vars, Finset.mem_union, not_or] at h
    rw [val, val, hp h.1, hq h.2]
  | cmp j p q hp hq =>
    simp only [vars, Finset.mem_union, not_or] at h
    rw [val, val, hp h.1, hq h.2]

/-- A single surviving contact varying in every coordinate forces
    all physical chain labels, with no assumption on path multiplicity. -/
theorem forced [Fintype I] {D : ℕ} {A : Type} [DecidableEq A]
    (g : Wire I J) (b : J → Option Bool) (w : I → ℝ)
    (lab : I × Fin D ↪ A) (live : Finset A)
    (dep : ∀ i ∈ vars (prune b g), ∀ j, lab (i,j) ∈ live)
    (width : ∀ i, jump (fun u => val (fun j => twice D (u j)) (prune b g)) w i) :
    Fintype.card I * D ≤ live.card := by
  have source : ∀ i, i ∈ vars (prune b g) := by
    intro i
    by_contra hi
    have hw := (jump_scale g b w i D).mp (width i) 1 zero_lt_one
    dsimp only at hw
    rw [insensitive _ _ _ _ hi, insensitive _ _ _ _ hi] at hw
    linarith
  have sub : Finset.univ.map lab ⊆ live := by
    intro a ha
    obtain ⟨⟨i,j⟩, _, rfl⟩ := Finset.mem_map.mp ha
    exact dep i (source i) j
  simpa using Finset.card_le_card sub

/-- Both slots are physical sums. The second slot is independent of
    every bypass, even if a comparison has been replaced by a child. -/
def offset (u : I → ℝ) : Wire I J → ℝ
| nil => 0
| var i => u i
| add p q | cmp _ p q => offset u p + offset u q

def pair (w u : I → ℝ) (b : J → Option Bool) : Wire I J → ℝ × ℝ
| nil => (0,0)
| var i => (w i + u i, u i)
| add p q =>
  let x := pair w u b p
  let y := pair w u b q
  (x.1 + y.1, x.2 + y.2)
| cmp j p q =>
  let x := pair w u b p
  let y := pair w u b q
  let l := x.1 + y.2
  let r := y.1 + x.2
  let v := match b j with
    | none => max l r
    | some true => l
    | some false => r
  (v, x.2 + y.2)

omit [DecidableEq I] in
theorem translated (g : Wire I J) (b : J → Option Bool) (w u : I → ℝ) :
    pair w u b g = (val w (prune b g) + offset u g, offset u g) := by
  induction g with
  | nil => simp [pair, val, prune, offset]
  | var i => rfl
  | add p q hp hq =>
    simp only [pair, hp, hq, offset, prune, val, Prod.mk.injEq, and_true]
    ring
  | cmp j p q hp hq =>
    have e (x y a c : ℝ) : max (x+a+c) (y+c+a) = max x y + (a+c) := by
      rw [add_assoc, add_assoc y, add_comm c, max_add_add_right]
    cases hb : b j with
    | none => simp [pair, hb, hp, hq, offset, prune, val, e]
    | some k =>
      cases k <;> simp [pair, hb, hp, hq, offset, prune] <;> ring

omit [DecidableEq I] in
theorem same_gap (p q : Wire I J) (b : J → Option Bool) (w u : I → ℝ) :
    (pair w u b p).1 + (pair w u b q).2 -
      ((pair w u b q).1 + (pair w u b p).2) =
    val w (prune b p) - val w (prune b q) := by
  rw [translated, translated]
  dsimp
  ring

#print axioms translated
#print axioms same_gap
end Wire
#print axioms Wire.chain
#print axioms Wire.scale
#print axioms Wire.jump_scale
#print axioms Wire.insensitive
#print axioms Wire.forced
end ApexPruning
