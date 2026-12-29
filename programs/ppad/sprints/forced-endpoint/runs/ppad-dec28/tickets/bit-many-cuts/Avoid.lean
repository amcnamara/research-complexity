import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Linarith

/- Representatives are selected in independent, possibly different alphabets.
   A test is a constant plus a sum of unary functions, one per slot. -/
namespace CutAvoid
open Finset

variable {I J K : Type} {A : I → Type} [Fintype I] [Fintype J]

def test (c : ℤ) (f : ∀ i, A i → ℤ) (x : ∀ i, A i) := c + ∑ i, f i (x i)

omit [Fintype I] in
/-- A function missing a coordinate has zero alternating sum. -/
lemma cancel [DecidableEq I] (s : Finset I) (i : I) (hi : i ∈ s)
    (v : Finset I → ℤ) (free : ∀ u, v (insert i u) = v u) :
    (∑ u ∈ s.powerset, (-1 : ℤ)^u.card * v u) = 0 := by
  have ht : i ∉ s.erase i := by simp
  rw [← insert_erase hi, sum_powerset_insert ht, ← sum_add_distrib]
  apply sum_eq_zero
  intro u hu
  have miss : i ∉ u := fun h => ht (mem_powerset.mp hu h)
  simp [free, card_insert_of_not_mem miss, pow_succ]

section Near
variable [DecidableEq I]

def chooseOn (x y : ∀ i, A i) (u : Finset I) (i : I) :=
  if i ∈ u then x i else y i

/-- A product of d affine tests on a larger subcube has zero alternating sum. -/
theorem alternating (c : J → ℤ) (f : J → ∀ i, A i → ℤ)
    (x y : ∀ i, A i) (s : Finset I) (small : Fintype.card J < s.card) :
    (∑ u ∈ s.powerset, (-1 : ℤ)^u.card *
      ∏ j, test (c j) (f j) (chooseOn x y u)) = 0 := by
  classical
  let part (u : Finset I) (j : J) : Option I → ℤ
    | none => c j
    | some i => f j i (chooseOn x y u i)
  have exp (u : Finset I) (j : J) :
      test (c j) (f j) (chooseOn x y u) = ∑ i, part u j i := by
    rw [Fintype.sum_option]
    rfl
  simp_rw [exp, Fintype.prod_sum, mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro m _
  have bound : (univ.image m).card < (s.image some).card := by
    rw [card_image_of_injective _ (Option.some_injective I)]
    exact lt_of_le_of_lt card_image_le (by simpa using small)
  have miss : ∃ i ∈ s, some i ∉ univ.image m := by
    by_contra! h
    apply (not_le_of_gt bound)
    apply card_le_card
    intro a ha
    obtain ⟨i, hi, rfl⟩ := mem_image.mp ha
    exact h i hi
  obtain ⟨i, hi, hma⟩ := miss
  apply cancel s i hi
  intro u
  apply prod_congr rfl
  intro j _
  cases hm : m j with
  | none => rfl
  | some b =>
    have ne : b ≠ i := by
      rintro rfl
      exact hma (mem_image.mpr ⟨j, mem_univ _, hm⟩)
    simp [part, chooseOn, ne]

/-- Keep a feasible product of tests, using old letters in at most d slots
    and taking the rest from an arbitrary preferred assignment. -/
theorem repair (c : J → ℤ) (f : J → ∀ i, A i → ℤ)
    (x y : ∀ i, A i) (ok : ∀ j, test (c j) (f j) x ≠ 0) :
    ∃ u : Finset I, u.card ≤ Fintype.card J ∧
      ∀ j, test (c j) (f j) (chooseOn x y u) ≠ 0 := by
  classical
  let P (u : Finset I) := ∏ j, test (c j) (f j) (chooseOn x y u)
  let F := univ.filter fun u => P u ≠ 0
  have start : univ ∈ F := by
    have eq : chooseOn x y univ = x := by funext i; simp [chooseOn]
    exact mem_filter.mpr ⟨mem_univ _, by
      unfold P
      rw [eq]
      exact prod_ne_zero_iff.mpr fun j _ => ok j⟩
  obtain ⟨s, hs, least⟩ := exists_min_image F card ⟨_, start⟩
  have ne : P s ≠ 0 := (mem_filter.mp hs).2
  refine ⟨s, ?_, fun j => prod_ne_zero_iff.mp ne j (mem_univ _)⟩
  by_contra! lt
  have alt : (∑ u ∈ s.powerset, (-1 : ℤ)^u.card * P u) = 0 :=
    alternating c f x y s lt
  rw [sum_eq_single_of_mem s (mem_powerset.mpr (Subset.refl _))] at alt
  · exact mul_ne_zero (pow_ne_zero _ (by decide)) ne alt
  · intro u hu hne
    have zero : P u = 0 := by
      by_contra hn
      have sub := mem_powerset.mp hu
      exact hne (eq_of_subset_of_card_le sub (least u (mem_filter.mpr ⟨mem_univ _, hn⟩)))
    rw [zero, mul_zero]

end Near

#print axioms cancel
#print axioms alternating
#print axioms repair

def total (u : ∀ i, A i → ℤ) (x : ∀ i, A i) : ℤ := ∑ i, u i (x i)

/-- Changing one representative costs at most one unit of the new bias. -/
theorem retain (c : J → ℤ) (f : J → ∀ i, A i → ℤ)
    (x y : ∀ i, A i) (ok : ∀ j, test (c j) (f j) x ≠ 0)
    (u : ∀ i, A i → ℤ) (step : ∀ i a b, u i a - u i b ≤ 1) :
    ∃ z, (∀ j, test (c j) (f j) z ≠ 0) ∧
      total u y - total u z ≤ (Fintype.card J : ℤ) := by
  classical
  obtain ⟨s, hs, feasible⟩ := repair c f x y ok
  refine ⟨chooseOn x y s, feasible, ?_⟩
  unfold total
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ i : I, if i ∈ s then (1 : ℤ) else 0 := by
      apply sum_le_sum
      intro i _
      by_cases h : i ∈ s
      · rw [if_pos h]
        exact step _ _ _
      · simp [chooseOn, h]
    _ = s.card := by simp [sum_boole]
    _ ≤ _ := by exact_mod_cast hs

def bad (t : ℕ) : Finset ℤ := Ioo (-(t : ℤ)) t

lemma bad_card (t : ℕ) : (bad t).card = 2*t-1 := by
  rw [bad, Int.card_Ioo]
  omega

variable [DecidableEq K] (v : K → ∀ i, A i → ℤ) (t : K → ℕ)

def meets (r : Finset K) (x : ∀ i, A i) :=
  ∀ k ∈ r, (t k : ℤ) ≤ |total (v k) x|

/-- Retain the old absolute biases, adding a new one at a cost of one
    unit for each forbidden integer of each old row. -/
theorem extendRow (r : Finset K) (k : K) (x y : ∀ i, A i)
    (step : ∀ i a b, v k i a - v k i b ≤ 1) (old : meets v t r x)
    (budget : (t k : ℤ) + ↑(∑ j ∈ r, (2*t j-1)) ≤ total (v k) y) :
    ∃ z, meets v t (insert k r) z := by
  classical
  let E := r.sigma fun j => bad (t j)
  let c (e : E) := -e.val.2
  let f (e : E) := v e.val.1
  have outside (z) : (∀ e : E, test (c e) (f e) z ≠ 0) ↔ meets v t r z := by
    constructor
    · intro h j hj
      by_contra! fail
      have b : total (v j) z ∈ bad (t j) := mem_Ioo.mpr (abs_lt.mp fail)
      let e : E := ⟨⟨j, total (v j) z⟩, mem_sigma.mpr ⟨hj,b⟩⟩
      exact h e (neg_add_cancel _)
    · intro h e eq
      have p := mem_sigma.mp e.property
      have small : |e.val.2| < (t e.val.1 : ℤ) := abs_lt.mpr (mem_Ioo.mp p.2)
      change -e.val.2 + total (v e.val.1) z = 0 at eq
      rw [show e.val.2 = total (v e.val.1) z by omega] at small
      exact not_lt_of_ge (h _ p.1) small
  obtain ⟨z, hz, loss⟩ := retain c f x y ((outside x).mpr old) (v k) step
  have count : Fintype.card E = ∑ j ∈ r, (2*t j-1) := by
    rw [Fintype.card_coe, card_sigma]
    simp_rw [bad_card]
  rw [count] at loss
  refine ⟨z, ?_⟩
  intro i hi
  rcases mem_insert.mp hi with rfl | h
  · apply le_trans _ (le_abs_self _)
    omega
  · exact (outside z).mp hz i h

/-- The last cut only has to pay for the forbidden values of earlier cuts.
    This hypothesis permits different bias targets and numbers of splits. -/
theorem simultaneous (s : Finset K) (start : ∀ i, A i)
    (step : ∀ k i a b, v k i a - v k i b ≤ 1)
    (budget : ∀ r ⊆ s, r.Nonempty → ∃ k ∈ r, ∃ y,
      (t k : ℤ) + ↑(∑ j ∈ r.erase k, (2*t j-1)) ≤ total (v k) y) :
    ∃ x, meets v t s x := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases s.eq_empty_or_nonempty with emp | ne
    · subst s
      exact ⟨start, fun _ h => by simp at h⟩
    obtain ⟨k, hk, y, hy⟩ := budget s (Subset.refl _) ne
    obtain ⟨x, hx⟩ := ih _ (erase_ssubset hk)
      (fun r sub => budget r (sub.trans (erase_subset _ _)))
    have ans := extendRow v t _ k x y (step k) hx hy
    rwa [insert_erase hk] at ans

omit [DecidableEq K] in
/-- Uniform integer threshold, with no analytic rounding loss. -/
theorem uniform (s : Finset K) (start : ∀ i, A i) (h a : ℕ)
    (step : ∀ k i x y, v k i x - v k i y ≤ 1)
    (peak : ∀ k ∈ s, ∃ y, (h : ℤ) ≤ total (v k) y)
    (cost : a + (s.card-1)*(2*a-1) ≤ h) :
    ∃ x, ∀ k ∈ s, (a : ℤ) ≤ |total (v k) x| := by
  classical
  apply simultaneous v (fun _ => a) s start step
  intro r sub ne
  obtain ⟨k, hk⟩ := ne
  obtain ⟨y, hy⟩ := peak k (sub hk)
  refine ⟨k, hk, y, le_trans ?_ hy⟩
  have cnt : (r.erase k).card ≤ s.card-1 := by
    rw [card_erase_of_mem hk]
    exact Nat.sub_le_sub_right (card_le_card sub) _
  have bound := (Nat.add_le_add_left (Nat.mul_le_mul_right (2*a-1) cnt) a).trans cost
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id]
  exact_mod_cast bound

#print axioms retain
#print axioms extendRow
#print axioms simultaneous
#print axioms uniform
section Masks
variable {G : Type} [Fintype G] {P : G → Type}
variable (side : K → ∀ g, P g → Bool)

/-- True is the row slot and false the column slot of a copy group. -/
def value (k : K) (p : G × Bool) (a : P p.1) : ℤ :=
  if side k p.1 a then (if p.2 then 1 else -1) else 0

def imbalance (k : K) (row col : ∀ g, P g) : ℤ :=
  ∑ g, ((if side k g (row g) then (1 : ℤ) else 0) -
        (if side k g (col g) then (1 : ℤ) else 0))

omit [DecidableEq K] in
lemma readPair (k : K) (z : ∀ p : G × Bool, P p.1) :
    total (A := fun p : G × Bool => P p.1) (value side k) z =
    imbalance side k (fun g => z (g,true)) (fun g => z (g,false)) := by
  unfold total imbalance
  rw [Fintype.sum_prod_type]
  apply sum_congr rfl
  intro g _
  simp only [Fintype.sum_bool, value, if_true, Bool.false_eq_true, if_false]
  split_ifs <;> decide

omit [DecidableEq K] in
/-- Supply a reference letter for each group and h split groups per cut.
    The row and column letter may agree, representing an omitted group. -/
theorem pairs (s : Finset K) (ref : ∀ g, P g) (h a : ℕ)
    (cross : ∀ k ∈ s, ∃ B : Finset G, h ≤ B.card ∧
      ∀ g ∈ B, ∃ u v, side k g u = true ∧ side k g v = false)
    (cost : a + (s.card-1)*(2*a-1) ≤ h) :
    ∃ row col, ∀ k ∈ s, (a : ℤ) ≤ |imbalance side k row col| := by
  classical
  let Slots (p : G × Bool) := P p.1
  have step (k) (i : G × Bool) (u w : Slots i) :
      value side k i u - value side k i w ≤ 1 := by
    unfold value
    split_ifs <;> decide
  have peak (k) (hk : k ∈ s) :
      ∃ y : ∀ p, Slots p, (h : ℤ) ≤ total (A := Slots) (value side k) y := by
    obtain ⟨B, size, split⟩ := cross k hk
    have pick (g : G) : ∃ u v, ((if side k g u then (1 : ℤ) else 0) -
        (if side k g v then (1 : ℤ) else 0)) = if g ∈ B then 1 else 0 := by
      by_cases hg : g ∈ B
      · obtain ⟨u,v,hu,hv⟩ := split g hg
        exact ⟨u, v, by simp [hu,hv,hg]⟩
      · exact ⟨ref g, ref g, by simp [hg]⟩
    choose row col ok using pick
    let y : ∀ p, Slots p := fun p => if p.2 then row p.1 else col p.1
    refine ⟨y, ?_⟩
    rw [readPair]
    change (h : ℤ) ≤ imbalance side k row col
    unfold imbalance
    simp_rw [ok]
    simpa [sum_boole] using (show (h : ℤ) ≤ B.card by exact_mod_cast size)
  obtain ⟨z, hz⟩ := uniform (A := Slots) (value side) s (fun p => ref p.1) h a
    step peak cost
  refine ⟨fun g => z (g,true), fun g => z (g,false), fun k hk => ?_⟩
  rw [← readPair]
  exact hz k hk

#print axioms readPair
#print axioms pairs

end Masks
end CutAvoid
