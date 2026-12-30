import WallCount

/- The inputs are linear pieces of an exact support function. A piece
   may have empty interior, and its output need not be a vertex. -/
namespace WinnerCount

open Module Incidence

variable {V I P J : Type} [AddCommGroup V] [Module ℝ V]

/-- Every form in the active span vanishes at the price. -/
lemma vanishes (a : I → Dual ℝ V) (x : V) {g : Dual ℝ V}
    (h : g ∈ tight a x) : g x = 0 := by
  have hker : tight a x ≤ LinearMap.ker (Dual.eval ℝ V x) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, hi, rfl⟩
    exact LinearMap.mem_ker.mpr hi
  exact LinearMap.mem_ker.mp (hker h)

variable [FiniteDimensional ℝ V] [Fintype I] [Fintype P] {k r : ℕ}

/-- The inequalities and one output form of each branch. -/
def Represents (a : I → Dual ℝ V) (d : P → Fin k → Dual ℝ V)
    (out : P → Dual ℝ V) : Prop :=
  (∀ x, ∃ p, Fits (d p) x) ∧
    ∀ p x, Fits (d p) x → (∀ i, a i x ≤ out p x) ∧ ∃ i, out p x = a i x

/-- At a well-chosen price for this same face, the tight branch rows
    have rank at most the size of the face. Subtracting a label from the
    output form gives a member of that span exactly for the winners. -/
theorem decode (a : I → Dual ℝ V) (d : P → Fin k → Dual ℝ V)
    (out : P → Dual ℝ V) (model : Represents a d out)
    (w : V) (v : I) (win : ∀ i, a i w ≤ a v w)
    (s : Finset I) (hs : ∀ i, i ∈ s ↔ a i w = a v w) :
    ∃ (p : P) (t : Finset (Fin k)), t.card ≤ s.card ∧
      ∀ i, i ∈ s ↔ out p - a i ∈ Submodule.span ℝ (d p '' (t : Set (Fin k))) := by
  classical
  let u := fun i => a v - a i
  have hw : Fits u w := fun i => sub_nonneg.mpr (win i)
  have hr : finrank ℝ (tight u w) ≤ s.card := by
    have sub : tight u w ≤ Submodule.span ℝ (↑(s.image u) : Set (Dual ℝ V)) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨i, hi, rfl⟩
      have eq : a v w - a i w = 0 := hi
      exact Submodule.subset_span (Finset.mem_image.mpr
        ⟨i, (hs i).mpr (sub_eq_zero.mp eq).symm, rfl⟩)
    exact (Submodule.finrank_mono sub).trans
      ((finrank_span_finset_le_card (R := ℝ) (s.image u)).trans Finset.card_image_le)
  obtain ⟨y, hy, heq, good⟩ := avoid u (fun b : P × Fin k => d b.1 b.2) hw
  obtain ⟨p, hp⟩ := model.1 y
  obtain ⟨upper, j, hit⟩ := model.2 p y hp
  have value : out p y = a v y :=
    le_antisymm (hit.le.trans (sub_nonneg.mp (hy j))) (upper v)
  have sub : tight (d p) y ≤ tight u w := by
    apply Submodule.span_le.mpr
    rintro _ ⟨l, hl, rfl⟩
    exact good (p, l) hl
  let g := fun i => out p - a i
  have major : ∀ x, Fits (d p) x → Fits g x :=
    fun x hx i => sub_nonneg.mpr ((model.2 p x hx).1 i)
  have forced : tight g y ≤ tight (d p) y := contained g (d p) major hp
  obtain ⟨t, ht, span⟩ := selectRows (d p) y rfl
  refine ⟨p, t, ht.le.trans ((Submodule.finrank_mono sub).trans hr), ?_⟩
  intro i
  rw [span, hs]
  constructor
  · intro h
    have hx : u i ∈ tight u w := active (sub_eq_zero.mpr h.symm)
    rw [← heq] at hx
    have hz : a v y - a i y = 0 := vanishes u y hx
    apply forced
    apply active
    change out p y - a i y = 0
    rw [value, hz]
  · intro h
    have hz : out p y - a i y = 0 := vanishes (d p) y h
    rw [value] at hz
    have hx : u i ∈ tight u y := active hz
    rw [heq] at hx
    have equal : a v w - a i w = 0 := vanishes u w hx
    exact (sub_eq_zero.mp equal).symm

/-- A family of distinct exposed sets of at most r labels is encoded by
    one branch and at most r tight row indices, in any input dimension. -/
theorem count [Fintype J] (a : I → Dual ℝ V) (d : P → Fin k → Dual ℝ V)
    (out : P → Dual ℝ V) (model : Represents a d out)
    (w : J → V) (v : J → I) (win : ∀ j i, a i (w j) ≤ a (v j) (w j))
    (s : J → Finset I) (hs : ∀ j i, i ∈ s j ↔ a i (w j) = a (v j) (w j))
    (different : Function.Injective s) (small : ∀ j, (s j).card ≤ r) :
    Fintype.card J ≤ Fintype.card P * ∑ l ∈ Finset.range (r+1), k.choose l := by
  classical
  let allSets := (Finset.range (r+1)).biUnion
    (fun l => Finset.powersetCard l (Finset.univ : Finset (Fin k)))
  have bound : allSets.card ≤ ∑ l ∈ Finset.range (r+1), k.choose l := by
    unfold allSets
    refine Finset.card_biUnion_le.trans ?_
    simp only [Finset.card_powersetCard, Finset.card_univ, Fintype.card_fin, le_refl]
  have witness (j : J) : ∃ (b : P) (t : ↥allSets),
      ∀ i, i ∈ s j ↔ out b - a i ∈ Submodule.span ℝ (d b '' (t.val : Set (Fin k))) := by
    obtain ⟨b, idx, hcard, read⟩ := decode a d out model (w j) (v j) (win j) (s j) (hs j)
    have hidx : idx ∈ allSets := Finset.mem_biUnion.mpr
      ⟨idx.card, Finset.mem_range.mpr (Nat.lt_succ_of_le (hcard.trans (small j))),
        Finset.mem_powersetCard.mpr ⟨Finset.subset_univ idx, rfl⟩⟩
    exact ⟨b, ⟨idx, hidx⟩, read⟩
  choose b t read using witness
  let code := fun j => (b j, t j)
  have inj : Function.Injective code := by
    intro j j' he
    obtain ⟨hb, ht⟩ : b j = b j' ∧ t j = t j' := Prod.mk.inj he
    apply different
    ext i
    rw [read j i, read j' i, hb, ht]
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_prod, Fintype.card_coe] at h
  exact h.trans (Nat.mul_le_mul_left _ bound)

/-- One binary choice per physical comparison. -/
theorem binary [Fintype J] (a : I → Dual ℝ V)
    (d : (Fin k → Bool) → Fin k → Dual ℝ V)
    (out : (Fin k → Bool) → Dual ℝ V) (model : Represents a d out)
    (w : J → V) (v : J → I) (win : ∀ j i, a i (w j) ≤ a (v j) (w j))
    (s : J → Finset I) (hs : ∀ j i, i ∈ s j ↔ a i (w j) = a (v j) (w j))
    (different : Function.Injective s) (small : ∀ j, (s j).card ≤ r) :
    Fintype.card J ≤ 2^k * ∑ l ∈ Finset.range (r+1), k.choose l := by
  simpa only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool] using
    count a d out model w v win s hs different small

#print axioms decode
#print axioms count
#print axioms binary

end WinnerCount
