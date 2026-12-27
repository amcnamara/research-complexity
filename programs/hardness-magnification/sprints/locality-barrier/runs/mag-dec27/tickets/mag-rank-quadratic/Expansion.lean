import Pullback
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fin.Tuple.Basic

/-! A single rank factorization of the weighted slack of a degree-k expansion.
The price halves on a coefficient branch that includes the next variable. -/
namespace QuadraticMasks
open EditedTrees SharedParity Finset

abbrev Address (n : ℕ) := Fin n → Bool

/-- Split square-free coefficients by absence or presence of one variable. -/
def Coeff : ℕ → ℕ → Type
  | 0, _ => Bool
  | _+1, 0 => Bool
  | n+1, k+1 => Coeff n (k+1) × Coeff n k

def step {n : ℕ} (u v : Address n → Bool) (z : Address (n+1)) :=
  if z 0 then u (Fin.tail z) ^^ v (Fin.tail z) else u (Fin.tail z)

def expand : (n k : ℕ) → Coeff n k → Address n → Bool
  | 0, _, a => fun _ => a
  | _+1, 0, a => fun _ => a
  | n+1, k+1, a => step (expand n (k+1) a.1) (expand n k a.2)

noncomputable def price : (n k : ℕ) → ℝ → Coeff n k → Coeff n k → ℝ
  | 0, _, q, a, b => q * mismatch a b
  | _+1, 0, q, a, b => q * mismatch a b
  | n+1, k+1, q, a, b =>
    price n (k+1) q a.1 b.1 + price n k (q/2) a.2 b.2

theorem twice (n k : ℕ) (q : ℝ) (a b : Coeff n k) :
    price n k (q*2) a b = 2 * price n k q a b := by
  induction n generalizing k q with
  | zero => simp only [price]; ring
  | succ n ih =>
    cases k with
    | zero => simp only [price]; ring
    | succ k =>
      simp only [price]
      rw [ih, show q * 2 / 2 = q / 2 * 2 by ring, ih]
      ring

theorem step_dist {n : ℕ} (a b c d : Address n → Bool) :
    dist (step a b) (step c d) = dist a c + dist (combine a b) (combine c d) := by
  let e : Bool × Address n ≃ Address (n+1) := Fin.consEquiv (fun _ => Bool)
  unfold dist
  rw [← Equiv.sum_comp e, Fintype.sum_prod_type, Fintype.sum_bool]
  simp [step, e, Fin.consEquiv, combine, add_comm]

theorem constant_dist (n : ℕ) (a b : Bool) :
    dist (fun _ : Address n => a) (fun _ => b) = 2^n * mismatch a b := by
  simp [dist, Address, Fintype.card_fun]

variable {X Y : Type}

def Width (A : X → Y → ℝ) (bound : ℕ) : Prop :=
  ∃ (K : Type) (_ : Fintype K), Fintype.card K ≤ bound ∧ Factors K A

theorem zeroWidth (bound : ℕ) : Width (fun _ : X => fun _ : Y => 0) bound := by
  refine ⟨Empty, inferInstance, by simp, fun _ _ => 0, fun _ _ => 0, ?_, ?_, ?_⟩
  all_goals simp

/-- Retain the first subtable, and XOR a shared copy into the second half.
Its price doubles while its terms are used only once. -/
theorem merge {n k : ℕ} (a : X → Address n → Bool) (b : X → Address n → Bool)
    (c : Y → Address n → Bool) (d : Y → Address n → Bool)
    (A B : X → Y → ℝ)
    (p : Width (fun x y => A x y - dist (a x) (c y)) (4*(k+1)*2^n))
    (q : Width (fun x y => B x y - dist (b x) (d y)) (4*k*2^n)) :
    Width (fun x y => 2*A x y + B x y - dist (step (a x) (b x)) (step (c y) (d y)))
      (4*(k+1)*2^(n+1)) := by
  obtain ⟨K, instK, hk, p⟩ := p
  obtain ⟨L, instL, hl, q⟩ := q
  refine ⟨(K ⊕ L) ⊕ Gates (Address n), inferInstance, ?_, ?_⟩
  · simp only [Fintype.card_sum, Gates, Fintype.card_prod, Address, Fintype.card_fun,
      Fintype.card_bool, Fintype.card_fin]
    exact (Nat.add_le_add_right (Nat.add_le_add hk hl) _).trans (by ring_nf; exact le_rfl)
  · convert addFactors (addFactors (scale p 2 (by norm_num)) q) (xorFactors a b c d) using 1
    funext x y
    rw [step_dist]
    ring

theorem expansion (n k : ℕ) (a : X → Coeff n k) (b : Y → Coeff n k) :
    Width (fun x y => price n k (2^n) (a x) (b y) -
      dist (expand n k (a x)) (expand n k (b y))) (4*k*2^n) := by
  induction n generalizing k with
  | zero =>
    simp only [price, expand, constant_dist, sub_self]
    exact zeroWidth _
  | succ n ih =>
    cases k with
    | zero =>
      simp only [price, expand, constant_dist, sub_self]
      exact zeroWidth _
    | succ k =>
      have l := ih (k+1) (fun x => (a x).1) (fun y => (b y).1)
      have r := ih k (fun x => (a x).2) (fun y => (b y).2)
      simp only [price, expand, pow_succ (2:ℝ), twice, mul_div_cancel_right₀ _ (two_ne_zero (α := ℝ))]
      exact merge _ _ _ _ _ _ l r

/-- A layer counts unequal coefficients of exactly one degree. -/
noncomputable def layer : (n k r : ℕ) → Coeff n k → Coeff n k → ℝ
  | 0, _, r, a, b => if r = 0 then mismatch a b else 0
  | _+1, 0, r, a, b => if r = 0 then mismatch a b else 0
  | n+1, k+1, 0, a, b => layer n (k+1) 0 a.1 b.1
  | n+1, k+1, r+1, a, b =>
      layer n (k+1) (r+1) a.1 b.1 + layer n k r a.2 b.2

theorem linearPrice (n : ℕ) (q : ℝ) (a b : Coeff n 1) :
    price n 1 q a b = q * layer n 1 0 a b + q / 2 * layer n 1 1 a b := by
  induction n with
  | zero => simp [price, layer]
  | succ n ih =>
    simp only [price, layer, ih]
    have h (u v : Coeff n 0) : price n 0 (q/2) u v = q/2 * layer n 0 0 u v := by
      cases n <;> simp [price, layer]
    rw [h]
    ring

theorem quadraticPrice (n : ℕ) (q : ℝ) (a b : Coeff n 2) :
    price n 2 q a b = q * layer n 2 0 a b + q / 2 * layer n 2 1 a b +
      q / 4 * layer n 2 2 a b := by
  induction n with
  | zero => simp [price, layer]
  | succ n ih =>
    simp only [price, layer, ih, linearPrice]
    ring

theorem quadraticSlack (n : ℕ) (a : X → Coeff n 2) (b : Y → Coeff n 2)
    (constant : ∀ x y, layer n 2 0 (a x) (b y) = 0) :
    Width (fun x y => 2^n / 2 * layer n 2 1 (a x) (b y) +
      2^n / 4 * layer n 2 2 (a x) (b y) -
      dist (expand n 2 (a x)) (expand n 2 (b y))) (8*2^n) := by
  have h := expansion n 2 a b
  simp only [quadraticPrice, constant, mul_zero, zero_add] at h
  exact h

section Code
variable {I K : Type} [Fintype I] [Fintype K] [DecidableEq K]

theorem tri (u v w : I → Bool) : dist u w ≤ dist u v + dist v w := by
  simp only [dist, ← sum_add_distrib]
  apply sum_le_sum
  intro i _
  cases u i <;> cases v i <;> cases w i <;> norm_num [mismatch]

/-- Only the row has to be an exact codeword. The column may even be tied. -/
theorem nearestSlack (code : K → I → Bool) (a : X → K) (v : Y → I → Bool) (b : Y → K)
    (κ γ : ℝ) (hk : 0 ≤ κ)
    (sep : ∀ j k, j ≠ k → 2*γ ≤ κ * dist (code j) (code k))
    (near : ∀ y j, dist (v y) (code (b y)) ≤ dist (v y) (code j)) :
    Factors K (fun x y => κ * dist (code (a x)) (v y) -
      if a x = b y then 0 else γ) := by
  let g := fun j y => κ * dist (code j) (v y) - if j = b y then 0 else γ
  suffices h : ∀ j y, 0 ≤ g j y from rowTypes a g h
  intro j y
  have h : dist (v y) (code j) = dist (code j) (v y) := by
    rw [dist_rise, dist_rise, add_comm]
  unfold g
  split
  · rw [sub_zero]
    apply mul_nonneg hk
    unfold dist
    apply sum_nonneg
    intro i _
    unfold mismatch
    split <;> norm_num
  · rename_i hne
    have d : dist (code j) (code (b y)) ≤ 2 * dist (code j) (v y) := by
      linarith [tri (code j) (v y) (code (b y)), near y j]
    linarith [sep j (b y) hne, mul_le_mul_of_nonneg_left d hk]

end Code

section Direction
variable {I : Type} [Fintype I]

theorem simultaneous (a b : I → Bool) (e : I ≃ I) :
    dist (a ∘ e) (b ∘ e) = dist a b := by
  exact Equiv.sum_comp e (fun i => mismatch (a i) (b i))

theorem xor_le (u v w z : I → Bool) :
    dist (combine u v) (combine w z) ≤ dist u w + dist v z := by
  simp only [dist, ← sum_add_distrib, combine]
  apply sum_le_sum
  intro i _
  cases u i <;> cases v i <;> cases w i <;> cases z i <;> norm_num [mismatch]

/-- A slope error at j means that the affine approximation to the
tree derivative flips everywhere under that translation. This forces
large influence in the opposite direction j. No regularity of i is used. -/
theorem opposite (tree affine : I → Bool) (i j : I ≃ I)
    (comm : ∀ z, i (j z) = j (i z))
    (flip : ∀ z, affine z ≠ affine (j z)) :
    (Fintype.card I : ℝ) ≤
      2 * dist affine (combine tree (tree ∘ i)) + 2 * dist tree (tree ∘ j) := by
  let f := combine tree (tree ∘ i)
  have flipped : dist affine (affine ∘ j) = (Fintype.card I : ℝ) := by
    simp [dist, mismatch, flip]
  have mixed : dist f (f ∘ j) ≤ 2 * dist tree (tree ∘ j) := by
    have h := xor_le tree (tree ∘ i) (tree ∘ j) ((tree ∘ j) ∘ i)
    rw [simultaneous] at h
    have eq : combine (tree ∘ j) ((tree ∘ j) ∘ i) = f ∘ j := by
      funext z
      simp [f, combine, comm]
    rw [eq, ← two_mul] at h
    exact h
  have turn : dist (f ∘ j) (affine ∘ j) = dist affine f := by
    rw [simultaneous, dist_rise, dist_rise, add_comm]
  change (Fintype.card I : ℝ) ≤ 2 * dist affine f + 2 * dist tree (tree ∘ j)
  linarith [tri affine f (affine ∘ j), tri f (f ∘ j) (affine ∘ j)]

end Direction

#print axioms opposite
#print axioms quadraticSlack
#print axioms nearestSlack
#print axioms expansion
end QuadraticMasks
