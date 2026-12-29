import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-! Equal-weight copies of samples encode a rational coupling. The
hypothesis on each view and one companion is marginal. No assumption
of mutual independence of the views appears. -/
namespace JointViews
open Finset

variable {Ω V W : Type} [Fintype V] [DecidableEq V] [DecidableEq W]
variable {L K : ℕ}

def fiber (s : Finset Ω) (v : Ω → V) (z : V) := s.filter (fun a => v a = z)

def Marginal (s : Finset Ω) (v : Ω → V) (w : Ω → W) (l : ℕ) :=
  ∀ z x, l * ((fiber s v z).filter (fun a => w a = x)).card ≤ (fiber s v z).card

def hit (s : Finset Ω) (v : Ω → V) (w : Ω → W) (bad : V → Finset W) :=
  s.filter fun a => w a ∈ bad (v a)

theorem cost (s : Finset Ω) (v : Ω → V) (w : Ω → W) (bad : V → Finset W)
    (bound : ∀ z, (bad z).card ≤ K) (hm : Marginal s v w L) :
    L * (hit s v w bad).card ≤ K * s.card := by
  have count (u : Finset Ω) : u.card = ∑ z, (fiber u v z).card :=
    card_eq_sum_card_fiberwise (f := v) (t := univ) (fun _ _ => mem_univ _)
  rw [count (hit s v w bad), count s, mul_sum, mul_sum]
  refine sum_le_sum (fun z _ => ?_)
  have eq : fiber (hit s v w bad) v z = (fiber s v z).filter (fun a => w a ∈ bad z) := by
    ext a
    simp only [fiber, hit, mem_filter]
    constructor
    · rintro ⟨⟨ha,h⟩,e⟩
      exact ⟨⟨ha,e⟩, e ▸ h⟩
    · rintro ⟨⟨ha,e⟩,h⟩
      exact ⟨⟨ha, e.symm ▸ h⟩,e⟩
  rw [eq, ← sum_card_fiberwise_eq_card_filter (fiber s v z) (bad z) w, mul_sum]
  calc
    _ ≤ ∑ _x ∈ bad z, (fiber s v z).card := sum_le_sum (fun x _ => hm z x)
    _ = (bad z).card * (fiber s v z).card := by simp
    _ ≤ _ := Nat.mul_le_mul_right _ (bound z)

-- Six ordered pairs of different positions of a triple.
theorem avoid (s : Finset Ω) (hs : s.Nonempty)
    (v : Fin 6 → Ω → V) (w : Fin 6 → Ω → W) (bad : V → Finset W)
    (bound : ∀ z, (bad z).card ≤ K)
    (hm : ∀ i, Marginal s (v i) (w i) L) (large : 6*K < L) :
    ∃ a ∈ s, ∀ i, w i a ∉ bad (v i a) := by
  classical
  by_contra! all
  let hits := fun i => hit s (v i) (w i) bad
  have sub : s ⊆ univ.biUnion hits := by
    intro a ha
    obtain ⟨i,hi⟩ := all a ha
    exact mem_biUnion.mpr ⟨i, mem_univ _, mem_filter.mpr ⟨ha,hi⟩⟩
  have falsebound : L*s.card ≤ 6*K*s.card := by
    calc
      _ ≤ L * ∑ i, (hits i).card :=
        Nat.mul_le_mul_left _ ((card_le_card sub).trans card_biUnion_le)
      _ = ∑ i, L * (hits i).card := mul_sum _ _ _
      _ ≤ ∑ _i : Fin 6, K*s.card := sum_le_sum (fun i _ => cost s _ _ bad bound (hm i))
      _ = 6*K*s.card := by simp [Nat.mul_assoc]
  exact Nat.not_lt_of_ge falsebound (Nat.mul_lt_mul_of_pos_right large (card_pos.mpr hs))

#print axioms cost
#print axioms avoid
end JointViews
