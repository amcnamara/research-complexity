import Cost
import Mathlib.Data.Fintype.Sigma

/-! The full three-axis counting bound. Each label fixes its vertex
and may depend on an arbitrary code of the table at that vertex. -/

namespace TripleCost

variable {A V L W : Type} [DecidableEq A]

def picked (p : Triple A) (y : Table A) : Triple Bool := fun i => y i (p i)

def plant (p : Triple A) (y : Table A) (a : Triple Bool) : Table A :=
  fun i u => if u = p i then a i else y i u

theorem restore (p : Triple A) (y : Table A) (a : Triple Bool) :
    plant p (plant p y a) (picked p y) = y := by
  funext i u
  by_cases h : u = p i <;> simp [picked, plant, h]

section
variable [Fintype A] [Fintype V] [Fintype L] [Fintype W] [DecidableEq W]

/-- For each vertex prescribe a triple of bits, from one word with a
unique violation there. Whenever these three bits are selected, some
label decoding to this vertex must trigger. On every table, any trigger
must witness wrong parity at the label's vertex. No condition on whether
other vertices are simultaneously violated is needed for soundness. -/
theorem lower (decode : L → V) (charge : V → Bool) (need : V → Triple Bool)
    (enc : L → Table A → W) (T : L → W → Finset (Triple A))
    (cover : ∀ v y p, picked p y = need v →
      ∃ l, decode l = v ∧ p ∈ T l (enc l y))
    (sound : ∀ l y, ∀ p ∈ T l (enc l y), hit y p (charge (decode l)))
    (b : ℕ) (hb : 1 ≤ b) (capacity : Fintype.card W ≤ 2^b) :
    Fintype.card V * Fintype.card A ^ 3 ≤ 72*b^3*Fintype.card L := by
  classical
  let Event := Σ l : L, Σ y : Table A, ↥(T l (enc l y))
  let recover : (Event × Triple Bool) → V × Table A × Triple A :=
    fun z => (decode z.1.1, plant z.1.2.2.val z.1.2.1 z.2, z.1.2.2.val)
  have onto : Function.Surjective recover := by
    rintro ⟨v,y,p⟩
    let y' := plant p y (need v)
    obtain ⟨l, hl, ht⟩ := cover v y' p (by funext i; simp [picked, y', plant])
    refine ⟨(⟨l, y', ⟨p, ht⟩⟩, picked p y), ?_⟩
    exact Prod.ext hl (Prod.ext (restore p y (need v)) rfl)
  have bound := Fintype.card_le_of_surjective recover onto
  have ne : Nonempty (Table A) := ⟨fun _ _ => false⟩
  have priceEvents : Fintype.card Event ≤
      Fintype.card L * (9*b^3*Fintype.card (Table A)) := by
    unfold Event
    rw [Fintype.card_sigma]
    have priceOne (l : L) : Fintype.card (Σ y : Table A, ↥(T l (enc l y))) ≤
        9*b^3*Fintype.card (Table A) := by
      simp only [Fintype.card_sigma, Fintype.card_coe]
      exact per_label (enc l) (T l) (charge (decode l)) b hb capacity (sound l)
    simpa using Finset.sum_le_sum (s := Finset.univ) (fun l _ => priceOne l)
  have tripleA : Fintype.card (Triple A) = Fintype.card A ^ 3 := by
    simp [Triple, Fintype.card_fun]
  have tripleBit : Fintype.card (Triple Bool) = 8 := by
    simp [Triple, Fintype.card_fun]
  rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_prod, tripleA, tripleBit] at bound
  apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos_iff.mpr ne)
  calc
    _ = Fintype.card V * (Fintype.card (Table A) * Fintype.card A ^ 3) := by ring
    _ ≤ Fintype.card Event * 8 := bound
    _ ≤ Fintype.card L * (9*b^3*Fintype.card (Table A)) * 8 := Nat.mul_le_mul_right 8 priceEvents
    _ = _ := by ring

#print axioms lower
end
end TripleCost
