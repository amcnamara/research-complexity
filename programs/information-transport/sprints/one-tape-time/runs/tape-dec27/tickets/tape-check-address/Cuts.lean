import Mathlib.Algebra.Order.Group.Int
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- A linearly ordered collection of sites. Each nonroot chooses an earlier
   parent in activation rank, not necessarily in spatial order. The root
   is its own parent and receives one extra edge from outside the order. -/

namespace AddressReview
open Finset

variable {n h k : ℕ}

def prefixSites (j : Fin (n + 1)) : Finset (Fin n) :=
  univ.filter fun v => v.val < j.val

def signed (p : Fin n → Fin n) (S : Finset (Fin n)) (v : Fin n) : ℤ :=
  (if v ∈ S then 1 else 0) - (if p v ≠ v ∧ p v ∈ S then 1 else 0)

def live (p : Fin n → Fin n) (S : Finset (Fin n)) : Finset (Fin n) :=
  univ.filter fun v => signed p S v ≠ 0

def profile (p : Fin n → Fin n) (r : Fin n → Fin h)
    (S : Finset (Fin n)) (a : Fin h) : ℤ :=
  ∑ v, if r v = a then signed p S v else 0

/-- For vertices of the least newly occurring rank, parent membership is unchanged. -/
theorem separate (p : Fin n → Fin n) (r : Fin n → Fin h)
    (down : ∀ v, p v ≠ v → r (p v) < r v)
    {S T : Finset (Fin n)} (st : S ⊂ T) :
    ∃ a, profile p r S a < profile p r T a := by
  obtain ⟨x, xt, xs⟩ := exists_of_ssubset st
  obtain ⟨u, hu, low⟩ := exists_min_image (T \ S) r ⟨x, mem_sdiff.mpr ⟨xt, xs⟩⟩
  obtain ⟨ut, us⟩ := mem_sdiff.mp hu
  have same (v : Fin n) (hv : r v = r u) :
      (p v ≠ v ∧ p v ∈ S) ↔ (p v ≠ v ∧ p v ∈ T) := by
    refine ⟨fun e => ⟨e.1, st.1 e.2⟩, fun e => ⟨e.1, ?_⟩⟩
    by_contra miss
    have small := low (p v) (mem_sdiff.mpr ⟨e.2, miss⟩)
    exact (not_lt_of_ge small) (hv ▸ down v e.1)
  refine ⟨r u, sum_lt_sum ?_ ?_⟩
  · intro v _
    by_cases eq : r v = r u
    · simp only [eq, if_true, signed, same v eq]
      by_cases vs : v ∈ S
      · simp [vs, st.1 vs]
      simp only [if_neg vs]
      split <;> omega
    simp [eq]
  · refine ⟨u, mem_univ u, ?_⟩
    simp only [if_true, signed, same u rfl, ut, us, if_false]
    omega

private theorem pack {V B : Type} [DecidableEq V] (f : V → B)
    (T : Finset V) (size : T.card ≤ k) :
    ∃ g : Fin k → Option B, ∀ value : Option B → ℤ, value none = 0 →
      ∑ i, value (g i) = ∑ v ∈ T, value (some (f v)) := by
  induction k generalizing T with
  | zero =>
    have eq := card_eq_zero.mp (Nat.eq_zero_of_le_zero size)
    exact ⟨fun _ => none, fun value pad => by simp [eq, pad]⟩
  | succ k ih =>
    rcases T.eq_empty_or_nonempty with emp | ⟨x, hx⟩
    · exact ⟨fun _ => none, fun value pad => by simp [emp, pad]⟩
    obtain ⟨g, good⟩ := ih (T.erase x) (by
      have := card_erase_add_one hx
      omega)
    refine ⟨Fin.cons (some (f x)) g, ?_⟩
    intro value pad
    rw [Fin.sum_univ_succ]
    simp only [Fin.cons_zero, Fin.cons_succ, good value pad]
    exact add_sum_erase T (fun v => value (some (f v))) hx

def value (a : Fin h) : Option (Fin h × Bool) → ℤ
  | none => 0
  | some (b, plus) => if b = a then (if plus then 1 else -1) else 0

theorem encode (p : Fin n → Fin n) (r : Fin n → Fin h)
    (S : Finset (Fin n)) (width : (live p S).card ≤ k) :
    ∃ g : Fin k → Option (Fin h × Bool), ∀ a, ∑ i, value a (g i) = profile p r S a := by
  obtain ⟨g, ok⟩ := pack (fun v => (r v, decide (v ∈ S))) (live p S) width
  refine ⟨g, fun a => ?_⟩
  rw [ok (value a) rfl, profile]
  calc
    _ = ∑ v ∈ live p S, if r v = a then signed p S v else 0 := by
      apply sum_congr rfl
      intro v hv
      have nz : signed p S v ≠ 0 := (mem_filter.mp hv).2
      by_cases vs : v ∈ S <;> by_cases ps : p v ≠ v ∧ p v ∈ S <;>
        simp [value, signed, vs, ps] at nz ⊢
    _ = _ := by
      apply sum_subset (subset_univ _)
      intro v _ out
      have z : signed p S v = 0 := by simpa [live] using out
      simp [z]

/-- A prefix cut is coded by at most k signed child ranks, padded with none. -/
theorem capacity (p : Fin n → Fin n) (r : Fin n → Fin h)
    (down : ∀ v, p v ≠ v → r (p v) < r v)
    (width : ∀ j : Fin (n + 1), (live p (prefixSites j)).card ≤ k) :
    n + 1 ≤ (h * 2 + 1) ^ k := by
  choose code ok using fun j => encode p r (prefixSites j) (width j)
  have diff (i j : Fin (n + 1)) (lt : i < j) : code i ≠ code j := by
    have sub : prefixSites i ⊂ prefixSites j := by
      constructor
      · intro v hv
        exact mem_filter.mpr ⟨mem_univ v, lt_trans (mem_filter.mp hv).2 lt⟩
      intro rev
      let v : Fin n := ⟨i.val, by omega⟩
      have yes : v ∈ prefixSites j := mem_filter.mpr ⟨mem_univ _, lt⟩
      exact lt_irrefl i.val (mem_filter.mp (rev yes)).2
    obtain ⟨a, ha⟩ := separate p r down sub
    intro eq
    rw [← ok i a, ← ok j a, eq] at ha
    exact lt_irrefl _ ha
  have inj : Function.Injective code := by
    intro i j eq
    rcases lt_trichotomy i j with ij | ij | ji
    · exact (diff i j ij eq).elim
    · exact ij
    · exact (diff j i ji eq.symm).elim
  simpa only [Fintype.card_fun, Fintype.card_prod, Fintype.card_option,
    Fintype.card_bool, Fintype.card_fin] using Fintype.card_le_of_injective code inj

#print axioms separate
#print axioms encode
#print axioms capacity
end AddressReview
