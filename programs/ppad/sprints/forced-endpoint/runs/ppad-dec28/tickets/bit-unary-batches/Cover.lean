import Net
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Union

namespace UnaryNet
open Finset
noncomputable section
open scoped Classical
variable {I Z : Type} [Fintype I] [Nonempty I] [Fintype Z]

def score (v : Z → ℝ) (D : Finset Z) := ∑ z ∈ D, v z

def best (v : Z → ℝ) (d : ℕ) :
    { E : Finset Z // E.card ≤ d ∧ ∀ D : Finset Z, D.card ≤ d → score v D ≤ score v E } := by
  let options := univ.filter (fun D : Finset Z => D.card ≤ d)
  have h : options.Nonempty := ⟨∅, by simp [options]⟩
  have ex : ∃ E : Finset Z, E.card ≤ d ∧
      ∀ D : Finset Z, D.card ≤ d → score v D ≤ score v E := by
    obtain ⟨E, he, top⟩ := options.exists_max_image (score v) h
    exact ⟨E, (mem_filter.mp he).2, fun D hd => top D (by simp [options, hd])⟩
  exact Classical.indefiniteDescription _ ex

def net (V : Finset (Z → ℝ)) (d k : ℕ) :=
  (univ : Finset (Fin k → ↥V)).image
    (fun f => (best (total (List.ofFn fun j => (f j).val)) d).val)

theorem netSize (V : Finset (Z → ℝ)) (d k : ℕ) :
    (net V d k).card ≤ V.card ^ k := by
  refine le_trans card_image_le ?_
  simp [Fintype.card_fun]

theorem netSmall (V : Finset (Z → ℝ)) (d k : ℕ)
    {E : Finset Z} (h : E ∈ net V d k) : E.card ≤ d := by
  obtain ⟨_, _, rfl⟩ := mem_image.mp h
  exact (best _ d).property.1

theorem catches (V : Finset (Z → ℝ)) (d k : ℕ)
    (p : I → Z → ℝ) (m : Z → ℝ) (R ε : ℝ)
    (pool : ∀ i, p i ∈ V)
    (mean : ∀ z, ∑ i, p i z = (Fintype.card I : ℝ) * m z)
    (size : ∀ i, ∑ z, p i z ^ 2 ≤ R) (pos : 0 < k) (ne : 0 ≤ ε) (nn : 0 ≤ R)
    (budget : (d : ℝ) * (k * R) ≤ (k * ε)^2) :
    ∃ E ∈ net V d k, ∀ D : Finset Z, D.card ≤ d → score m D ≤ score m E + 2*ε := by
  obtain ⟨xs, hk, hv, hx⟩ := catchHeavy p m R ε d k mean size pos ne nn budget
  let E := best (total xs) d
  refine ⟨E.val, ?_, fun D hd => hx D E.val hd E.property.1 (E.property.2 D hd)⟩
  have good (j : Fin xs.length) : xs.get j ∈ V := by
    obtain ⟨i, hi⟩ := hv _ (xs.get_mem j)
    exact hi.symm ▸ pool i
  let f : Fin k → ↥V := fun j => ⟨xs.get (j.cast hk.symm), good _⟩
  have same : List.ofFn (fun j => (f j).val) = xs := by
    rw [← List.ofFn_congr hk xs.get, List.ofFn_get]
  apply mem_image.mpr
  exact ⟨f, mem_univ _, by rw [same]⟩

/-- Uniform counting version for a fixed history. Every realization has the
same pool. The single-set count is the only probability premise. -/
theorem count {Ω : Type} [Fintype Ω]
    (V : Finset (Z → ℝ)) (d k b : ℕ)
    (p : Ω → I → Z → ℝ) (m : Ω → Z → ℝ) (R ε t : ℝ)
    (pool : ∀ u i, p u i ∈ V)
    (mean : ∀ u z, ∑ i, p u i z = (Fintype.card I : ℝ) * m u z)
    (size : ∀ u i, ∑ z, p u i z ^ 2 ≤ R) (pos : 0 < k) (ne : 0 ≤ ε) (nn : 0 ≤ R)
    (budget : (d : ℝ) * (k * R) ≤ (k * ε)^2)
    (fixed : ∀ E : Finset Z, E.card ≤ d →
      (univ.filter (fun u => t ≤ score (m u) E)).card ≤ b) :
    (univ.filter (fun u => ∃ D : Finset Z, D.card ≤ d ∧
      t + 2*ε ≤ score (m u) D)).card ≤ V.card ^ k * b := by
  let bad (E : Finset Z) := univ.filter (fun u => t ≤ score (m u) E)
  refine le_trans (card_le_card (t := (net V d k).biUnion bad) ?_)
    ((card_biUnion_le_card_mul _ bad b
      (fun E h => fixed E (netSmall V d k h))).trans (Nat.mul_le_mul_right b (netSize V d k)))
  intro u hu
  obtain ⟨D, hd, hD⟩ := (mem_filter.mp hu).2
  obtain ⟨E, he, hE⟩ := catches V d k (p u) (m u) R ε (pool u) (mean u) (size u)
    pos ne nn budget
  exact mem_biUnion.mpr ⟨E, he, mem_filter.mpr ⟨mem_univ _, le_of_add_le_add_right
    (hD.trans (hE D hd))⟩⟩

#print axioms netSize
#print axioms catches
#print axioms count
end
end UnaryNet
