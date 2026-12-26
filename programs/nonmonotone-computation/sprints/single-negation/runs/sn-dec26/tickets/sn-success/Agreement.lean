import Std

/-!
Pointwise voting, for a fixed data word. A row can be present repeatedly.
A padded row has zero guards at its missing positions. The only hypothesis
on the guard evaluator is correctness when given the true earlier values.
-/
namespace Agreement

variable {I : Type}

def hits (P : I → Bool) : List I → Nat
  | [] => 0
  | i :: rest => (P i).toNat + hits P rest

theorem lower (l : List I) (P Q : I → Bool)
    (h : ∀ i, P i = true → Q i = true) : hits P l ≤ hits Q l := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons i t ih =>
    have hi := h i
    simp only [hits]
    cases a : P i <;> cases b : Q i <;> simp_all <;> omega

theorem overlap (l : List I) (P Q R : I → Bool)
    (h : ∀ i, P i = true → Q i = true → R i = true) :
    hits P l + hits Q l ≤ l.length + hits R l := by
  induction l with
  | nil => simp [hits]
  | cons i t ih =>
    have hi := h i
    have one : (P i).toNat + (Q i).toNat ≤ 1 + (R i).toNat := by
      cases a : P i <;> cases b : Q i <;> cases c : R i <;> simp_all
    simp only [hits,List.length_cons]
    omega

theorem eitherCount (l : List I) (y : I → Bool) :
    hits y l + hits (fun i => !(y i)) l = l.length := by
  induction l with
  | nil => rfl
  | cons i t ih =>
    simp only [hits,List.length_cons]
    cases y i <;> simp <;> omega

def tallied (l : List I) (f : Bool) (y : I → Bool) :=
  hits (if f then y else fun i => !(y i)) l

theorem majority (l : List I) (f : Bool) (y : I → Bool)
    (h : l.length < 2 * tallied l f y) :
    decide (l.length < 2 * hits y l) = f := by
  have pair := eitherCount l y
  cases f <;> simp only [tallied, if_true, Bool.false_eq_true, if_false] at h
  · exact decide_eq_false (by omega)
  · exact decide_eq_true (by omega)

abbrev Word := Nat → Bool

-- read i j w evaluates row i's j-th guard under the shared previous inputs w.
theorem align (l : List I) (K : I → Bool) (p : Nat) (actual : I → Word)
    (mode shared : Word) (read : I → Nat → Word → Bool)
    (mass : l.length < 2 * hits K l)
    (same : ∀ i, K i = true → ∀ j, j < p → actual i j = mode j)
    (frozen : ∀ i j w, j < p → (∀ k, k < j → w k = actual i k) →
      read i j w = actual i j)
    (step : ∀ j, j < p →
      shared j = decide (l.length < 2 * hits (fun i => read i j shared) l)) :
    ∀ j, j < p → shared j = mode j := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro hj
    rw [step j hj]
    apply majority
    have aux : hits K l ≤ tallied l (mode j) (fun i => read i j shared) := by
      apply lower
      intro i hi
      have pre : ∀ k, k < j → shared k = actual i k := by
        intro k hk
        have hp := Nat.lt_trans hk hj
        exact (ih k hk hp).trans (same i hi k hp).symm
      have rr := (frozen i j shared hj pre).trans (same i hi j hj)
      cases hh : mode j <;> simp [rr,hh]
    omega

-- On matching rows the final shared answer is the actual answer.
theorem joint (l : List I) (K : I → Bool) (f : Bool) (y z : I → Bool)
    (matchOut : ∀ i, K i = true → z i = y i) :
    hits K l + tallied l f y ≤ l.length + tallied l f z := by
  apply overlap
  intro i hi good
  cases f <;> simpa [matchOut i hi] using good

theorem interior (l : List I) (K : I → Bool) (f : Bool) (y z : I → Bool)
    (matchOut : ∀ i, K i = true → z i = y i)
    (gap : 3 * l.length < 2 * (hits K l + tallied l f y)) :
    decide (l.length < 2 * hits z l) = f := by
  have h := joint l K f y z matchOut
  apply majority
  omega

-- When the common NOT input is 0, the substituted output is an upper
-- bound on every actual output. At 1 it is a lower bound.
theorem endpoints (l : List I) (K : I → Bool) (f b : Bool) (y z : I → Bool)
    (matchOut : ∀ i, K i = true → z i = y i)
    (zero : b = false → ∀ i, y i = true → z i = true)
    (one : b = true → ∀ i, z i = true → y i = true)
    (a : Nat) (pos : 0 < a) (mass : 2*l.length + 9*a ≤ 3*hits K l)
    (success : 2*l.length ≤ 3*tallied l f y + 3*a) :
    (if b then decide (l.length + 5*a ≤ 3*hits z l)
     else decide (2*l.length ≤ 3*hits z l + 5*a)) = f := by
  have h := joint l K f y z matchOut
  have py := eitherCount l y
  have pz := eitherCount l z
  cases b
  · have up := lower l y z (zero rfl)
    cases f <;> simp [tallied] at * <;> omega
  · have down := lower l z y (one rfl)
    cases f <;> simp [tallied] at * <;> omega

#print axioms align
#print axioms interior
#print axioms endpoints

-- r is a fixed numerical transcript. Rows only contribute their own
-- statistical rank and output here. Cut implementation is a separate step.
def oddVote (r v : Nat) (y : Bool) := decide (2*r + 1 ≤ 2*v + y.toNat)

theorem cutBounds (l : List I) (r : Nat) (v : I → Nat) (y : I → Bool) :
    let z := fun i => oddVote r (v i) (y i)
    hits y l ≤ hits z l + hits (fun i => decide (v i < r)) l ∧
    hits z l ≤ hits y l + hits (fun i => decide (r < v i)) l := by
  induction l with
  | nil => simp [hits]
  | cons i t ih =>
    simp only [hits] at *
    have loc :
        (y i).toNat ≤ (oddVote r (v i) (y i)).toNat + (decide (v i < r)).toNat ∧
        (oddVote r (v i) (y i)).toNat ≤ (y i).toNat + (decide (r < v i)).toNat := by
      rcases Nat.lt_trichotomy (v i) r with h|h|h
      · have h' : ¬ r < v i := by omega
        have off : ¬ 2*r + 1 ≤ 2*v i + (y i).toNat := by cases y i <;> simp <;> omega
        simp [oddVote, h, h', off]
        cases y i <;> simp
      · cases y i <;> simp [oddVote,h]
      · have h' : ¬ v i < r := by omega
        have on : 2*r + 1 ≤ 2*v i + (y i).toNat := by omega
        simp [oddVote, h, h', on]
        cases y i <;> simp
    omega

-- Compare two possibly different data inputs with the same median.
-- left and right are the empirical tails on the positive and negative input.
theorem separate (yes no left right oddYes oddNo : Nat)
    (lo : yes ≤ oddYes + left) (hi : oddNo ≤ no + right)
    (margin : no + right + left < yes) : oddNo < oddYes := by
  omega

-- Skipping the d-th falling pair flattens exactly that one transition.
def shrink (d k : Nat) := k - (if d ≤ k then 1 else 0)

theorem oneSkip (W d k : Nat) (hd : 0 < d) (h : d ≤ W) (hk : k ≤ W) :
    shrink d k < W ∧
    (0 < k → shrink d k = shrink d (k-1) + (if d = k then 0 else 1)) := by
  unfold shrink
  by_cases a : d ≤ k <;> by_cases b : d ≤ k-1 <;> by_cases c : d = k <;>
    simp only [a,b,if_true,if_false] <;> simp only [c,if_true,if_false] <;> omega

-- Rank at a level k is k or k-1. Its only variable CDF cut is k.
theorem oneCut (d k j : Nat) (hd : 0 < d) :
    shrink d k < j ↔ k < j ∨ (j = k ∧ d ≤ k) := by
  unfold shrink
  split <;> omega

#print axioms cutBounds
#print axioms separate
#print axioms oneSkip
#print axioms oneCut
end Agreement
