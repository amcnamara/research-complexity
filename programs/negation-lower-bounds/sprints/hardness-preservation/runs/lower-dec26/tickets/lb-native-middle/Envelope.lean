import Std

namespace LabelTransfer

/- Integer units after clearing denominators. Each table cell has a
   separate test average and shift. The labels specify no circuit inputs. -/

-- Extract a common shift from dual constraints on the nonempty row.
theorem offset {X Z : Type} (a f : X → Int) (b g : Z → Int)
    (x0 : X) (attained : ∀ x, a x - f x ≤ a x0 - f x0)
    (dual : ∀ x z, a x - b z ≤ f x - g z) :
    ∃ c : Int, (∀ x, a x ≤ f x + c) ∧ (∀ z, g z + c ≤ b z) := by
  refine ⟨a x0 - f x0, ?_, ?_⟩
  · intro x
    have := attained x
    omega
  · intro z
    have := dual x0 z
    omega

def clamp (cap z : Int) := max 0 (min cap z)

-- A positive cut of the clipped maximum of row minima is a disjunction
-- of conjunctions, using only thresholds of the sampled vote counts.
theorem cut {I J : Type} (vote shift : I → J → Int)
    (row : I → Int) (top cap u : Int)
    (rowLower : ∀ i j, row i ≤ vote i j + shift i j)
    (rowExact : ∀ i, ∃ j, vote i j + shift i j = row i)
    (topUpper : ∀ i, row i ≤ top)
    (topExact : ∃ i, row i = top)
    (pos : 0 < u) (le : u ≤ cap) :
    u ≤ clamp cap top ↔ ∃ i, ∀ j, u - shift i j ≤ vote i j := by
  unfold clamp
  constructor
  · intro h
    obtain ⟨i, hi⟩ := topExact
    refine ⟨i, fun j => ?_⟩
    have := rowLower i j
    omega
  · rintro ⟨i, h⟩
    obtain ⟨j, hj⟩ := rowExact i
    have := topUpper i
    have v := h j
    omega

-- For the actual first label, the chosen row is sufficient.
theorem lower {J : Type} (f sampled shift : J → Int) (j : J)
    (a cap top loss : Int) (capA : a ≤ cap) (nonneg : 0 ≤ loss)
    (side : ∀ k, a ≤ f k + shift k)
    (error : ∀ k, f k - sampled k ≤ loss)
    (minimum : sampled j + shift j ≤ top) :
    a ≤ clamp cap top + loss := by
  have := side j
  have := error j
  unfold clamp
  omega

-- For the actual second label one column bounds the maximizing row.
theorem upper {I : Type} (f sampled shift : I → Int) (i : I)
    (b cap top loss : Int) (capB : 0 ≤ b) (nonneg : 0 ≤ loss)
    (side : ∀ k, f k + shift k ≤ b)
    (error : ∀ k, sampled k - f k ≤ loss)
    (maximum : top ≤ sampled i + shift i) :
    clamp cap top ≤ b + loss := by
  have hs := side i
  have he := error i
  unfold clamp
  omega

-- The pointwise comparison can be summed on arbitrary repeated atoms.
structure Atom where
  a : Int
  b : Int
  x : Int
  z : Int
  rowLoss : Int
  colLoss : Int

def Good (w : Atom) : Prop :=
  w.a ≤ w.x + w.rowLoss ∧ w.z ≤ w.b + w.colLoss

theorem combine (xs : List Atom) (every : ∀ w ∈ xs, Good w)
    (drop budget : Int)
    (tests : (xs.map (fun w => w.x-w.z)).sum ≤ drop)
    (errors : (xs.map (fun w => w.rowLoss+w.colLoss)).sum ≤ budget) :
    (xs.map (fun w => w.a-w.b)).sum ≤ drop+budget := by
  induction xs generalizing drop budget with
  | nil => simp at tests errors ⊢; omega
  | cons w ws ih =>
    have hw : Good w := every _ (by simp)
    have rest : ∀ u ∈ ws, Good u := fun u hu => every u (by simp [hu])
    simp only [List.map_cons, List.sum_cons] at tests errors ⊢
    have h := ih rest (drop-(w.x-w.z)) (budget-(w.rowLoss+w.colLoss))
      (by omega) (by omega)
    unfold Good at hw
    omega

#print axioms offset
#print axioms cut
#print axioms lower
#print axioms upper
#print axioms combine

end LabelTransfer
