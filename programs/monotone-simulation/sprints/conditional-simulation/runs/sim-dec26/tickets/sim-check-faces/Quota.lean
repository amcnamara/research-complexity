import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset

/- One quota gate with an arbitrary finite number of disjoint children.
   Child spaces may differ. The cut circuits enter only through the
   local gap hypothesis, applied with all other children fixed. -/
namespace FaceQuota
open Finset

variable {I : Type} [Fintype I] {E : I → Type}
abbrev Profile (E : I → Type) := (i : I) → E i

structure Game (E : I → Type) where
  vote : (i : I) → E i → Bool
  low : Profile E
  high : Profile E
  bottom : ∀ i, vote i (low i) = false
  top : ∀ i, vote i (high i) = true
  rank : Profile E → ℕ
  price : I → ℕ
  k : ℕ  -- quota minus one

def same (i : I) (x y : Profile E) : Prop := ∀ j, j ≠ i → x j = y j

namespace Game
variable (G : Game E)

def tally (x : Profile E) := ∑ i, (G.vote i (x i)).toNat

-- Coordinatewise endpoint bounds and a local yes/no pair for every
-- positive child price in every context with k other yes votes.
structure Valid : Prop where
  low : ∀ i x y, same i x y → x i = G.low i → G.rank x ≤ G.rank y
  high : ∀ i x y, same i x y → x i = G.high i → G.rank y ≤ G.rank x
  gap : ∀ i x, 0 < G.price i →
    G.tally x = G.k + (G.vote i (x i)).toNat →
    ∃ y z, same i x y ∧ same i x z ∧ G.tally y = G.k+1 ∧
      G.tally z = G.k ∧ G.rank y + G.price i ≤ G.rank z

def ready (x y : Profile E) (i : I) :=
  (x i = G.high i ∧ y i = G.high i) ∨ (x i = G.low i ∧ y i = G.low i)

-- Change just the yes profile at a high child, or just the no profile
-- at a low child. A zero price can be skipped even at a rank tie.
theorem step (valid : G.Valid) (x y : Profile E)
    (hx : G.tally x = G.k+1) (hy : G.tally y = G.k)
    (i : I) (common : G.ready x y i) :
    ∃ x' y', same i x x' ∧ same i y y' ∧
      G.tally x' = G.k+1 ∧ G.tally y' = G.k ∧
      G.rank x' + G.price i + G.rank y ≤ G.rank x + G.rank y' := by
  have refl (z : Profile E) : same i z z := fun _ _ => rfl
  by_cases cost : G.price i = 0
  · exact ⟨x,y,refl x,refl y,hx,hy,by omega⟩
  rcases common with h|l
  · obtain ⟨a,b,ha,hb,ta,_,gap⟩ := valid.gap i x (by omega)
      (by rw [hx,h.1,G.top]; rfl)
    have cap := valid.high i x b hb h.1
    exact ⟨a,y,ha,refl y,ta,hy,by omega⟩
  · obtain ⟨a,b,ha,hb,_,tb,gap⟩ := valid.gap i y (by omega)
      (by rw [hy,l.2,G.bottom]; rfl)
    have cap := valid.low i y a ha l.2
    exact ⟨x,b,refl x,hb,hx,tb,by omega⟩

theorem collect (valid : G.Valid) (S : Finset I) (x y : Profile E)
    (hx : G.tally x = G.k+1) (hy : G.tally y = G.k)
    (common : ∀ i ∈ S, G.ready x y i) :
    ∃ a b, G.tally a = G.k+1 ∧ G.tally b = G.k ∧
      G.rank a + (∑ i ∈ S, G.price i) + G.rank y ≤ G.rank x + G.rank b := by
  classical
  induction S using Finset.induction_on generalizing x y with
  | empty => exact ⟨x,y,hx,hy,by simp⟩
  | @insert i S hi ih =>
    obtain ⟨u,v,hu,hv,tu,tv,gap⟩ :=
      G.step valid x y hx hy i (common i (mem_insert_self i S))
    have rest (j : I) (hj : j ∈ S) : G.ready u v j := by
      have ne : j ≠ i := fun eq => hi (eq ▸ hj)
      unfold ready
      rw [← hu j ne, ← hv j ne]
      exact common _ (mem_insert_of_mem hj)
    obtain ⟨a,b,ta,tb,sum⟩ := ih u v tu tv rest
    refine ⟨a,b,ta,tb,?_⟩
    rw [sum_insert hi]
    omega

theorem quota (valid : G.Valid) (range : G.k < Fintype.card I)
    (paid : 0 < ∑ i, G.price i) :
    ∃ x y, G.tally x = G.k+1 ∧ G.tally y = G.k ∧
      G.rank x + (∑ i, G.price i) ≤ G.rank y := by
  classical
  have pivot : ∃ i, 0 < G.price i := by
    by_contra h
    have zero : ∑ i, G.price i = 0 := sum_eq_zero fun i _ =>
      Nat.eq_zero_of_not_pos (fun pos => h ⟨i,pos⟩)
    omega
  obtain ⟨p,pos⟩ := pivot
  have room : G.k ≤ (univ.erase p).card := by
    rw [card_erase_of_mem (mem_univ _), card_univ]
    omega
  obtain ⟨H,sub,sz⟩ := exists_subset_card_eq room
  have away : p ∉ H := fun hp => (mem_erase.mp (sub hp)).1 rfl
  let z : Profile E := fun i => if i ∈ H then G.high i else G.low i
  have score : G.tally z = G.k := by
    unfold tally
    calc
      _ = ∑ i : I, if i ∈ H then (1 : ℕ) else 0 := by
        apply sum_congr rfl
        intro i _
        by_cases hi : i ∈ H <;> simp [z,hi,G.top,G.bottom]
      _ = G.k := by simp [sum_boole,sz]
  obtain ⟨x,y,hx,hy,tx,ty,gap⟩ := valid.gap p z pos (by simp [score,z,away,G.bottom])
  have rest (i : I) (hi : i ∈ univ.erase p) : G.ready x y i := by
    have ne := (mem_erase.mp hi).1
    unfold ready
    rw [← hx i ne, ← hy i ne]
    by_cases h : i ∈ H <;> simp [z,h]
  obtain ⟨a,b,ta,tb,sum⟩ := G.collect valid (univ.erase p) x y tx ty rest
  refine ⟨a,b,ta,tb,?_⟩
  have total := add_sum_erase univ G.price (mem_univ p)
  omega

#print axioms step
#print axioms collect
#print axioms quota
end Game
end FaceQuota
