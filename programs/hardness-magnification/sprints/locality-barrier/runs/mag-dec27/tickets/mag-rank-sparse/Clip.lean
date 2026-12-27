import Expansion

/-! The rank cost of cutting a cubic coefficient vector down to one global cap. -/
namespace SparseMasks
open EditedTrees SharedParity QuadraticMasks Finset

variable {X Y : Type}

theorem cubicPrice (n : ℕ) (q : ℝ) (a b : Coeff n 3) :
    price n 3 q a b = q * layer n 3 0 a b + q / 2 * layer n 3 1 a b +
      q / 4 * layer n 3 2 a b + q / 8 * layer n 3 3 a b := by
  induction n with
  | zero => simp [price, layer]
  | succ n ih =>
    simp only [price, layer, ih, quadraticPrice]
    ring

theorem cubicSlack (n : ℕ) (a : X → Coeff n 3) (b : Y → Coeff n 3)
    (constant : ∀ x y, layer n 3 0 (a x) (b y) = 0) :
    Width (fun x y => 2^n / 2 * layer n 3 1 (a x) (b y) +
      2^n / 4 * layer n 3 2 (a x) (b y) + 2^n / 8 * layer n 3 3 (a x) (b y) -
      dist (expand n 3 (a x)) (expand n 3 (b y))) (12*2^n) := by
  have h := expansion n 3 a b
  simp only [cubicPrice, constant, mul_zero, zero_add] at h
  exact h

variable {M : ℕ}
abbrev Word (M : ℕ) := Fin M → Bool
abbrev Terms (M : ℕ) := (Fin M ⊕ Fin M) ⊕ Unit

def keep (j : ℕ) (u : Word M) : Word M := fun i => if i.val ≤ j then u i else false
def drop (j : ℕ) (u : Word M) : Word M := fun i => if i.val ≤ j then false else u i

/-- With coordinates numbered from zero, M means that no cutoff was needed. -/
structure Cut (u : X → Word M) (r : ℝ) where
  pos : X → ℕ
  bound : ∀ x, pos x ≤ M
  full : ∀ x, pos x < M → wt (keep (pos x) (u x)) = r
  cap : ∀ x, wt (keep (pos x) (u x)) ≤ r

variable {u : X → Word M} {v : Y → Word M} {r : ℝ}

def loss (a : Cut u r) (b : Cut v r) (x : X) (y : Y) : ℝ :=
  2 * dist (u x) (v y) - dist (keep (a.pos x) (u x)) (keep (b.pos y) (v y))

theorem loss_symm (a : Cut u r) (b : Cut v r) (x : X) (y : Y) :
    loss a b x y = loss b a y x := by
  simp only [loss, dist_rise, add_comm]

theorem splitRise (s t : Word M) {j k : ℕ} (h : j ≤ k) :
    rise t s = rise (keep k t) (keep j s) + rise t (drop j s) := by
  unfold rise
  rw [← sum_add_distrib]
  refine sum_congr rfl (fun i _ => ?_)
  by_cases p : i.val ≤ j
  · simp [keep, drop, p, p.trans h, one]
  · simp [keep, drop, p, one]

theorem ordered (s t : X → Word M) (z w : Y → Word M) (j : ℕ)
    (ht : ∀ x, t x = keep j (s x)) (hr : ∀ x, wt (t x) = r)
    (hw : ∀ y, ∃ k, j ≤ k ∧ w y = keep k (z y)) (hs : ∀ y, wt (w y) ≤ r) :
    Factors (Terms M) (fun x y => 2 * dist (s x) (z y) - dist (t x) (w y)) := by
  have left := scale (transpose (riseFactors z (fun x => drop j (s x)))) 2 (by norm_num)
  have right := scale (riseFactors s z) 2 (by norm_num)
  have gap := singleFactor (fun _ : X => (1:ℝ)) (fun y => r - wt (w y))
    (fun _ => zero_le_one) (fun y => sub_nonneg.mpr (hs y))
  convert addFactors (addFactors left right) gap using 1
  funext x y
  obtain ⟨k, jk, hk⟩ := hw y
  have h := splitRise (s x) (z y) jk
  rw [← ht x, ← hk] at h
  simp only [one_mul, dist_rise]
  linarith [wt_rise (t x) (w y), hr x]

/-- The relation is either ≤ or <, so exactly one orientation receives ties. -/
theorem orient (a : Cut u r) (b : Cut v r) (R : ℕ → ℕ → Prop) [DecidableRel R]
    (sub : ∀ j k, R j k → j ≤ k) :
    Factors (Fin M × Terms M) (fun x y =>
      if a.pos x < M ∧ R (a.pos x) (b.pos y) then loss a b x y else 0) := by
  let A (j : Fin M) (x : X) := decide (a.pos x = j.val)
  let B (j : Fin M) (y : Y) := decide (R j.val (b.pos y))
  let W (j : Fin M) (x : X) (y : Y) :=
    if A j x = true ∧ B j y = true then loss a b x y else 0
  have hw : ∀ j, Factors (Terms M) (W j) := by
    intro j
    apply pad (A j) (B j) true true (loss a b)
    apply ordered (X := {x // A j x = true}) (Y := {y // B j y = true})
      (fun x => u x.val) (fun x => keep (a.pos x.val) (u x.val))
      (fun y => v y.val) (fun y => keep (b.pos y.val) (v y.val)) j.val (r := r)
    · intro x
      rw [show a.pos x.val = j.val from of_decide_eq_true x.property]
    · intro x
      apply a.full
      rw [show a.pos x.val = j.val from of_decide_eq_true x.property]
      exact j.isLt
    · intro y
      exact ⟨_, sub _ _ (of_decide_eq_true y.property), rfl⟩
    · intro y
      exact b.cap y.val
  convert sumFactors W hw using 1
  funext x y
  simp only [W, A, B, decide_eq_true_eq]
  by_cases h : a.pos x < M
  · rw [sum_eq_single (⟨a.pos x,h⟩ : Fin M)]
    · simp [h]
    · intro i _ hi
      exact if_neg (fun p => hi (Fin.ext p.1.symm))
    · simp
  · rw [if_neg (fun p => h p.1)]
    symm
    apply sum_eq_zero
    intro j _
    apply if_neg
    intro p
    exact h (p.1.trans_lt j.isLt)

theorem last (a : Cut u r) (b : Cut v r) :
    Factors (Fin M ⊕ Fin M) (fun x y =>
      if a.pos x = M ∧ b.pos y = M then loss a b x y else 0) := by
  let A (x : X) := decide (a.pos x = M)
  let B (y : Y) := decide (b.pos y = M)
  have allKept (s : Word M) : keep M s = s := by
    funext i
    simp [keep, i.isLt.le]
  have h : Factors (Fin M ⊕ Fin M) (fun (x : {x // A x = true})
      (y : {y // B y = true}) => loss a b x.val y.val) := by
    convert distFactors (X := {x // A x = true}) (Y := {y // B y = true})
      (fun x => u x.val) (fun y => v y.val) using 1
    funext x y
    simp only [loss, show a.pos x.val = M from of_decide_eq_true x.property,
      show b.pos y.val = M from of_decide_eq_true y.property, allKept]
    ring
  simpa only [A, B, decide_eq_true_eq] using pad A B true true (loss a b) h

theorem clipSlack (a : Cut u r) (b : Cut v r) :
    Width (loss a b) ((2*M+1)^2) := by
  have f := orient a b (· ≤ ·) (fun _ _ h => h)
  have g := transpose (orient b a (· < ·) (fun _ _ h => Nat.le_of_lt h))
  refine ⟨((Fin M × Terms M) ⊕ (Fin M × Terms M)) ⊕ (Fin M ⊕ Fin M),
    inferInstance, ?_, ?_⟩
  · simp only [Fintype.card_sum, Fintype.card_prod, Fintype.card_fin, Terms,
      Fintype.card_unit]
    ring_nf
    omega
  · convert addFactors (addFactors f g) (last a b) using 1
    funext x y
    rw [loss_symm b a]
    have hx := a.bound x
    have hy := b.bound y
    split_ifs <;> first | omega | ring

#print axioms cubicSlack
#print axioms clipSlack
end SparseMasks
