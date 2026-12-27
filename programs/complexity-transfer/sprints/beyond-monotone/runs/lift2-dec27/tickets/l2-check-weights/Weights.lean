import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- Independent tests of the hit count and of a single-layer cut.
   The host construction and lower bound on a leaf are separate hypotheses. -/
namespace WeightCheck

/-- Maximum excess of prefix length over six times the number of marks.
    The empty prefix contributes zero. -/
def excess : List Bool → ℕ
  | [] => 0
  | true :: xs => excess xs - 5
  | false :: xs => excess xs + 1

theorem allPrefixes (xs : List Bool) (i : ℕ) (hi : i ≤ xs.length) :
    i ≤ 6 * (xs.take i).count true + excess xs := by
  induction xs generalizing i with
  | nil => simp_all
  | cons a xs ih =>
    cases i with
    | zero => omega
    | succ i =>
      have h := ih i (by simpa using hi)
      cases a <;> simp [excess, List.count_cons] <;> omega

/-- Three unmarked symbols and one marked symbol. Count words by prepending
    their first letter. The argument of f is the excess of the entire word. -/
def mass : ℕ → (ℕ → ℕ) → ℕ
  | 0, f => f 0
  | n+1, f => mass n (fun z => 3 * f (z+1) + f (z-5))

theorem longer (n : ℕ) (f : ℕ → ℕ) (hf : Monotone f) :
    4 * mass n f ≤ mass (n+1) f := by
  induction n generalizing f with
  | zero =>
    have h := hf (Nat.zero_le 1)
    simp only [mass, Nat.zero_add, Nat.zero_sub]
    omega
  | succ n ih =>
    apply ih (fun z => 3 * f (z+1) + f (z-5))
    intro i j h
    exact Nat.add_le_add (Nat.mul_le_mul_left 3 (hf (by omega))) (hf (by omega))

theorem integrate (n : ℕ) (f g h k : ℕ → ℕ)
    (hyp : ∀ z, f z + 4 * g z ≤ 4 * h z + k z) :
    mass n f + 4 * mass n g ≤ 4 * mass n h + mass n k := by
  induction n generalizing f g h k with
  | zero => exact hyp 0
  | succ n ih =>
    simp only [mass]
    apply ih
    intro z
    have a := hyp (z+1)
    have b := hyp (z-5)
    omega

theorem constant (n c : ℕ) : mass n (fun _ => c) = c * 4^n := by
  induction n generalizing c with
  | zero => simp [mass]
  | succ n ih =>
    rw [mass, ih, pow_succ]
    ring

theorem drift (z : ℕ) : 3 * (z+1)^2 + (z-5)^2 + 4*z ≤ 4*z^2 + 28 := by
  by_cases h : 5 ≤ z
  · obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le h
    rw [Nat.add_sub_cancel_left]
    exact le_of_eq (by ring)
  · have e : z-5 = 0 := by omega
    rw [e]
    nlinarith [Nat.sub_eq_zero_of_le (show z ≤ 5 by omega), Nat.zero_le ((5-z)^2)]

/-- The square of the maximum is nondecreasing in expectation. A reflected
    step has negative square drift above seven. No stopping theorem. -/
theorem seven (n : ℕ) : mass n id ≤ 7 * 4^n := by
  have low := longer n (fun z => z^2) (fun _ _ h => Nat.pow_le_pow_left h 2)
  have high := integrate n _ id (fun z => z^2) (fun _ => 28) drift
  rw [mass] at low
  rw [constant] at high
  omega

#print axioms allPrefixes
#print axioms seven

section Layer

/-- A step of the descending chain. At x, inv x records the NOT outputs
    that are one. The binary circuit remaining after cutting them is
    monotone in that set. Hardness excludes every fixed choice of cut bits. -/
theorem changedRow {I X A B : Type} [DecidableEq I]
    (inv : X → Finset I) (out : X → Finset I → Prop)
    (top : X) (row : A → X) (col : B → X)
    (less : ∀ a, inv top ⊆ inv (row a)) (less' : ∀ b, inv top ⊆ inv (col b))
    (inc : ∀ x u v, u ⊆ v → out x u → out x v)
    (yes : ∀ a, out (row a) (inv (row a)))
    (no : ∀ b, ¬ out (col b) (inv (col b)))
    (hard : ∀ u, (∀ a, out (row a) u) → (∀ b, ¬ out (col b) u) → False) :
    ∃ a, inv top ⊂ inv (row a) := by
  classical
  by_contra absent
  apply hard (inv top)
  · intro a
    have same : inv top = inv (row a) := by
      apply Finset.Subset.antisymm (less a)
      by_contra h
      exact absent ⟨a, less a, h⟩
    rw [same]
    exact yes a
  · intro b h
    exact no b (inc _ _ _ (less' b) h)

/-- Count changes of physical bits. Different intervals may have completely
    different upper endpoints. The excess ones lie among the hits or exceptions. -/
theorem withinInterval {I : Type} [DecidableEq I] (z : ℕ → Finset I)
    (n : ℕ) (hits exceptions : Finset I)
    (up : ∀ i < n, z i ⊂ z (i+1))
    (cover : z n ⊆ z 0 ∪ hits ∪ exceptions) : n ≤ hits.card + exceptions.card := by
  have h : ∀ j ≤ n, (z 0).card + j ≤ (z j).card := by
    intro j hj
    induction j with
    | zero => simp
    | succ j ih =>
      have next := Finset.card_lt_card (up j hj)
      have prev := ih (by omega)
      omega
  have a := Finset.card_le_card cover
  have b := Finset.card_union_le (z 0 ∪ hits) exceptions
  have c := Finset.card_union_le (z 0) hits
  have endpt := h n (Nat.le_refl _)
  omega

#print axioms changedRow
#print axioms withinInterval
end Layer
end WeightCheck
