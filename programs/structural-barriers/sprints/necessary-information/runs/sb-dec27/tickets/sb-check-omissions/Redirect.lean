import Mathlib.Data.Fintype.Pi
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Check the redirected second address and two public parities.
Each coefficient is a pair of bits. One choice for each position is
shared across the two addresses. A false match uses the real input
for both checks, even on an edge redirected inside a leaf. -/

namespace OmissionCheck
open Finset
variable {K : Type}

abbrev Word (K : Type) := K → Bool
abbrev Tag := ZMod 2 × ZMod 2

/-- Candidates for a leaf after following the true bit if possible.
If that edge is missing, all candidates are in the other child. -/
def follow (i : Word K) : List K → Finset (Word K) → Finset (Word K)
  | [], s => s
  | k :: ks, s =>
    let t := s.filter (fun j => j k = i k)
    follow i ks (if t.Nonempty then t else s)

theorem valid (i : Word K) (ks : List K) (s : Finset (Word K)) (h : s.Nonempty) :
    (follow i ks s).Nonempty ∧ follow i ks s ⊆ s := by
  induction ks generalizing s with
  | nil => exact ⟨h,Subset.rfl⟩
  | cons k ks ih =>
    simp only [follow]
    split
    · rename_i ht
      exact ⟨(ih _ ht).1, (ih _ ht).2.trans (filter_subset _ _)⟩
    exact ih _ h

theorem faithful (i : Word K) (ks : List K) (s : Finset (Word K)) (h : i ∈ s) :
    ∀ j ∈ follow i ks s, ∀ k ∈ ks, j k = i k := by
  induction ks generalizing s with
  | nil => simp
  | cons k ks ih =>
    have hit : i ∈ s.filter (fun j => j k = i k) := mem_filter.mpr ⟨h,rfl⟩
    simp only [follow, if_pos (show (s.filter (fun j => j k = i k)).Nonempty from ⟨i,hit⟩)]
    intro j hj a ha
    rcases List.mem_cons.mp ha with rfl|ha
    · exact (mem_filter.mp ((valid i ks _ ⟨i,hit⟩).2 hj)).2
    exact ih _ hit j hj a ha

variable [Fintype K]

def check (t : K → Tag) (x : Word K) := ∑ k, if x k then t k else 0
def diff (x i : Word K) := univ.filter fun k => x k ≠ i k

lemma checks (t : K → Tag) (x i : Word K) :
    check t x + check t i = ∑ k ∈ diff x i, t k := by
  have cancel : ∀ a : Tag, a + a = 0 := by decide
  rw [check, check, ← sum_add_distrib, diff, sum_filter]
  refine sum_congr rfl fun k _ => ?_
  cases x k <;> cases i k <;> simp [cancel]

variable [DecidableEq K]

/-- A bad seed has sum zero on the differing positions. Replacing
one coefficient by any pair is injective on bad seeds times pairs. -/
theorem four (D : Finset K) (h : D.Nonempty) (B : Finset (K → Tag))
    (zero : ∀ t ∈ B, ∑ k ∈ D, t k = 0) :
    4 * B.card ≤ Fintype.card (K → Tag) := by
  obtain ⟨a,ha⟩ := h
  let enc : Tag × (K → Tag) → (K → Tag) := fun p k => if k = a then p.1 else p.2 k
  have inj : Set.InjOn enc ↑((univ : Finset Tag) ×ˢ B) := by
    rintro ⟨u,t⟩ ht ⟨v,w⟩ hw eq
    have uv : u = v := by simpa [enc] using congrFun eq a
    have away (k : K) (hk : k ≠ a) : t k = w k := by simpa [enc,hk] using congrFun eq k
    have rest : ∑ k ∈ D.erase a, t k = ∑ k ∈ D.erase a, w k :=
      sum_congr rfl fun k hk => away k (mem_erase.mp hk).1
    have zt := zero t (mem_product.mp ht).2
    have zw := zero w (mem_product.mp hw).2
    rw [← add_sum_erase _ _ ha, rest] at zt
    rw [← add_sum_erase _ _ ha] at zw
    exact Prod.ext uv (funext fun k => by
      by_cases same : k = a
      · rw [same]
        exact add_right_cancel (zt.trans zw.symm)
      exact away k same)
  have count := card_le_univ (((univ : Finset Tag) ×ˢ B).image enc)
  rwa [card_image_of_injOn inj,card_product,card_univ,show Fintype.card Tag = 4 by decide] at count

def answer (t : K → Tag) (x i j : Word K) (V : Word K → Bool) :=
  if check t x + check t i = 0 then V j else false

theorem pointwise (s : Finset (Word K)) (x i j : Word K) (V : Word K → Bool)
    (hx : x ∈ s) (hj : j ∈ follow i univ.toList s) :
    j ∈ s ∧ 4 * (univ.filter (fun t : K → Tag =>
      answer t x i j V ≠ if x = i then V i else false)).card ≤ Fintype.card (K → Tag) := by
  refine ⟨(valid _ _ _ ⟨x,hx⟩).2 hj, ?_⟩
  by_cases equal : x = i
  · subst x
    have ji : j = i := funext fun k => faithful i _ s hx j hj k (by simp)
    simp [answer,checks,diff,ji]
  have ne : (diff x i).Nonempty := by
    by_contra empty
    exact equal (funext fun k => by
      by_contra no
      exact empty ⟨k,mem_filter.mpr ⟨mem_univ _,no⟩⟩)
  apply four (diff x i) ne
  intro t ht
  by_contra no
  exact (mem_filter.mp ht).2 (by simp [answer,checks,no,equal])

#print axioms valid
#print axioms faithful
#print axioms checks
#print axioms four
#print axioms pointwise
end OmissionCheck
