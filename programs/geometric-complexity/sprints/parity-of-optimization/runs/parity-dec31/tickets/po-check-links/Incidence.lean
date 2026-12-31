import PinnedCounts
import Mathlib.Data.Real.Basic

/- Independent bridges into and out of the finite bound at the review pin.
   Read C as the complement of the row. See replay.py for the import. -/
namespace IncidenceAudit
open Finset CoverCount
variable {α : Type*} [DecidableEq α]

def layerPart (r : ℕ) (B : Finset (Finset α)) := B.filter (fun F => F.card = r)

def volume (k d : ℕ) := ∑ j ∈ range (min k d + 1), k.choose j

theorem truncate (k d : ℕ) : volume k d = ∑ j ∈ range (d + 1), k.choose j := by
  unfold volume
  apply sum_subset (range_mono (by omega))
  intro x hx hn
  rw [mem_range] at hx hn
  exact Nat.choose_eq_zero_of_lt (by omega)

/-- Q contains full column families. Use set images so both duplicate
    full families and coincident restrictions incur just one charge. -/
theorem project (V : Finset α) (Q : Finset (Finset (Finset α))) (n r b : ℕ)
    (hr : 0 < r) (hr' : 2*r ≤ n)
    (rows : ∀ C ∈ V.powersetCard n, ∃ P ⊆ Q, P.card ≤ 2^b ∧
      (∀ F ∈ C.powersetCard r, ∃ B ∈ P, F ∈ B) ∧
      (∀ B ∈ P, ∀ F ∈ B, (F \ C).card ≠ 1)) :
    V.card.choose n ≤ (Q.image (layerPart r)).card * volume V.card (sizeBound n r b) := by
  rw [truncate]
  apply rowBound V _ n r b hr hr'
  · intro B hb F hf
    obtain ⟨B', _, rfl⟩ := mem_image.mp hb
    exact (mem_filter.mp hf).2
  · intro C hc
    obtain ⟨P, hp, hsize, hcov, havoid⟩ := rows C hc
    refine ⟨P.image (layerPart r), image_subset_image hp, card_image_le.trans hsize, ?_, ?_⟩
    · intro F hf
      obtain ⟨B, hb, hF⟩ := hcov F hf
      exact ⟨layerPart r B, mem_image_of_mem _ hb,
        mem_filter.mpr ⟨hF, (mem_powersetCard.mp hf).2⟩⟩
    · intro B hb F hf
      obtain ⟨B', hb', rfl⟩ := mem_image.mp hb
      exact havoid B' hb' F (mem_filter.mp hf).1

/-- Price evaluation with t participating singles and all their internal pairs. -/
theorem slack (t : ℕ) : (1 : ℝ) - t + 2*t.choose 2 = (1 - (t : ℝ))^2 := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [show (t+1).choose 2 = t.choose 1 + t.choose 2 from Nat.choose_succ_succ t 1,
        Nat.choose_one_right, Nat.cast_add, Nat.cast_add, Nat.cast_one]
    linarith

variable {I : Type*} [Fintype I] [Nonempty I]

/-- Full coefficient supports, including the sets at zero price gaps. -/
noncomputable def words (V : Finset α) (a : Finset α → I → Finset α → ℝ)
    (C : Finset α) (i : I) := V.powerset.filter (fun F => 0 < a C i F)

noncomputable def menus (V : Finset α) (a : Finset α → I → Finset α → ℝ)
    (i : I) := V.powerset.image (fun C => words V a C i)

/-- One simultaneous assignment, with no link or genericity assumptions.
    Only the evaluations on the specified row layer are needed. -/
theorem oneLabel (V : Finset α) (n r b : ℕ) (hr : 0 < r) (hr' : 2*r ≤ n)
    (hg : Fintype.card I ≤ 2^b) (a : Finset α → I → Finset α → ℝ)
    (gap : Finset α → I → ℝ)
    (ha : ∀ C ∈ V.powersetCard n, ∀ i, ∀ F ∈ V.powerset, 0 ≤ a C i F)
    (hz : ∀ C ∈ V.powersetCard n, ∀ i, 0 ≤ gap C i)
    (val : ∀ C ∈ V.powersetCard n, ∀ F ∈ V.powerset,
      ∑ i, a C i F * gap C i = 1 - ((F \ C).card : ℝ) + 2*((F \ C).powersetCard 2).card) :
    ∃ i, V.card.choose n ≤ (Fintype.card I * (menus V a i).card) *
      volume V.card (sizeBound n r b) := by
  classical
  have eval : ∀ C ∈ V.powersetCard n, ∀ F ∈ V.powerset,
      ∑ i, a C i F * gap C i = (1 - ((F \ C).card : ℝ))^2 := by
    intro C hc F hf
    rw [val C hc F hf, card_powersetCard]
    exact slack _
  let Q := univ.biUnion (menus V a)
  have proj : V.card.choose n ≤ (Q.image (layerPart r)).card *
      volume V.card (sizeBound n r b) := by
    apply project V Q n r b hr hr'
    intro C hc
    have hcv := (mem_powersetCard.mp hc).1
    let active := univ.filter (fun i => 0 < gap C i)
    refine ⟨active.image (words V a C), ?_, ?_, ?_, ?_⟩
    · intro B hb
      obtain ⟨i, _, rfl⟩ := mem_image.mp hb
      exact mem_biUnion.mpr ⟨i, mem_univ _,
        mem_image_of_mem (fun D => words V a D i) (mem_powerset.mpr hcv)⟩
    · apply card_image_le.trans
      exact (card_filter_le _ _).trans (by simpa using hg)
    · intro F hf
      have hfc := (mem_powersetCard.mp hf).1
      have hfv := mem_powerset.mpr (hfc.trans hcv)
      have pos : 0 < ∑ i, a C i F * gap C i := by
        simp [eval C hc F hfv, sdiff_eq_empty_iff_subset.mpr hfc]
      by_contra no
      apply not_le.mpr pos
      refine sum_nonpos fun i _ => ?_
      by_cases hi : 0 < gap C i
      · have hw : a C i F ≤ 0 := by
          by_contra! h
          exact no ⟨words V a C i, mem_image_of_mem _
            (show i ∈ active from mem_filter.mpr ⟨mem_univ _, hi⟩), mem_filter.mpr ⟨hfv, h⟩⟩
        exact mul_nonpos_of_nonpos_of_nonneg hw hi.le
      · exact mul_nonpos_of_nonneg_of_nonpos (ha C hc i F hfv) (le_of_not_gt hi)
    · intro B hb F hf h1
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hb
      obtain ⟨hfv, hai⟩ := mem_filter.mp hf
      have pos : 0 < ∑ j, a C j F * gap C j :=
        sum_pos' (fun j _ => mul_nonneg (ha C hc j F hfv) (hz C hc j))
          ⟨i, mem_univ _, mul_pos hai (mem_filter.mp hi).2⟩
      simp [eval C hc F hfv, h1] at pos
  obtain ⟨i, _, hi⟩ := exists_max_image univ (fun i => (menus V a i).card) univ_nonempty
  refine ⟨i, proj.trans (Nat.mul_le_mul_right _ ?_)⟩
  calc
    _ ≤ Q.card := card_image_le
    _ ≤ ∑ j, (menus V a j).card := card_biUnion_le
    _ ≤ ∑ _j : I, (menus V a i).card := sum_le_sum hi
    _ = _ := by rw [sum_const, nsmul_eq_mul, Nat.cast_id, card_univ]

#print axioms slack
#print axioms project
#print axioms oneLabel
end IncidenceAudit
