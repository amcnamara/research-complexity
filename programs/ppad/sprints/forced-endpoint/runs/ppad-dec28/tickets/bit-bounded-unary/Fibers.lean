import Swap
import Likelihood
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset

/-! The first-list equivalence classes and the measured events in batches.md. -/
namespace SingleUse
open Likelihood Finset
open scoped Classical
noncomputable section

variable {I J B : Type} [Fintype I] [Fintype J] [Fintype B] [DecidableEq J]

abbrev Wires (I J B : Type) := (I → B) × (B → Lab I J)
abbrev Obs (I J B : Type) := (I → B) × (B → Finset (Lab I J))

variable (T : Tree I J B) (σ : I → J)

def data (a : Wires I J B) : Rows I J B := ⟨σ, a.2, a.1⟩
def active := univ.filter (fun z : Lab I J => z.2 = σ z.1)
def imageOf (g : I → B) := univ.image g

def part (b : B) (z : Lab I J) :=
  univ.filter (fun t => ∀ v, (v, Site.s (.w b)) ∈ T.first → v.r z = v.r t)
def view (a : Wires I J B) : Obs I J B :=
  (a.1, fun b => part T b (a.2 b))

omit [Fintype B] [DecidableEq J] in
theorem selfMem (b : B) (z : Lab I J) : z ∈ part T b z := by
  simp [part]

omit [Fintype B] [DecidableEq J] in
theorem samePart (b : B) (z z' : Lab I J) :
    part T b z' = part T b z ↔ z' ∈ part T b z := by
  constructor
  · intro e
    rw [← e]
    exact selfMem T b z'
  · intro e
    have h := (mem_filter.mp e).2
    ext t
    simp only [part, mem_filter, mem_univ, true_and]
    exact ⟨fun g v hv => (h v hv).trans (g v hv),
      fun g v hv => (h v hv).symm.trans (g v hv)⟩

omit [DecidableEq J] in
theorem fiber (a y : Wires I J B) :
    view T y = view T a ↔ y.1 = a.1 ∧ y.2 ∈ Fintype.piFinset (view T a).2 := by
  simp only [view, Prod.mk.injEq, Fintype.mem_piFinset]
  exact ⟨fun h => ⟨h.1, fun b => (samePart T b _ _).mp (congrFun h.2 b)⟩,
    fun h => ⟨h.1, funext fun b => (samePart T b _ _).mpr (h.2 b)⟩⟩

def confined (a : Wires I J B) :=
  ∀ i b, cell T (data σ a) i b → b ∈ imageOf a.1

def failures := (univ.filter (confined T σ)).image (view T)

theorem determined {a y : Wires I J B} (h : view T y = view T a) :
    confined T σ y ↔ confined T σ a := by
  obtain ⟨hg, hf⟩ := (fiber T a y).mp h
  have tests : sameFirst T (data σ a) (data σ y) := by
    intro v b hv
    exact (mem_filter.mp (Fintype.mem_piFinset.mp hf b)).2 v hv
  have e := (projected T (data σ a) (data σ y) rfl hg.symm tests).2
  unfold confined
  rw [e, hg]

theorem failure_iff (a : Wires I J B) :
    view T a ∈ failures T σ ↔ confined T σ a := by
  constructor
  · intro h
    obtain ⟨y, hy, same⟩ := mem_image.mp h
    exact (determined T σ same).mp (mem_filter.mp hy).2
  · intro h
    exact mem_image_of_mem _ (mem_filter.mpr ⟨mem_univ _, h⟩)

omit [DecidableEq J] in
theorem subsetView {a : Obs I J B} {y : Wires I J B} (h : view T y = a) :
    y.1 = a.1 ∧ y.2 ∈ Fintype.piFinset a.2 := by
  subst a
  exact (fiber T y y).mp rfl

theorem countView {a : Obs I J B} (ha : ∃ y, view T y = a) :
    (univ.filter (fun y => view T y = a)).card = base a.2 := by
  obtain ⟨w, rfl⟩ := ha
  symm
  unfold base
  have eq : (Fintype.piFinset (view T w).2).image (fun f => (w.1, f)) =
      (univ.filter (fun y => view T y = view T w)) := by
    ext y
    rw [mem_filter, fiber, mem_image]
    constructor
    · rintro ⟨f, hf, rfl⟩
      exact ⟨mem_univ _, rfl, hf⟩
    · rintro ⟨_, he, hy⟩
      exact ⟨y.2, hy, Prod.ext he.symm rfl⟩
  rw [← eq, card_image_of_injective _ (fun _ _ e => Prod.mk.inj e |>.2)]

theorem totalCount (A : Finset (Obs I J B)) (ha : ∀ a ∈ A, ∃ y, view T y = a) :
    ∑ a ∈ A, base a.2 = (univ.filter (fun y => view T y ∈ A)).card := by
  let S := univ.filter (fun y => view T y ∈ A)
  have sur (y) (hy : y ∈ S) : view T y ∈ A := (mem_filter.mp hy).2
  have count := sum_fiberwise_of_maps_to sur (fun _ => (1 : ℕ))
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id, mul_one] at count
  refine Eq.trans ?_ count
  refine sum_congr rfl fun a h => ?_
  rw [← countView T (ha a h)]
  apply congrArg Finset.card
  ext y
  simp only [S, mem_filter, mem_univ, true_and]
  exact ⟨fun e => ⟨e.symm ▸ h, e⟩, And.right⟩

/-- The event for which the intact probability is lower bounded by hand.
No exposure assumption is included. -/
def eligible (o : I) (c : B) (a : Wires I J B) :=
  legal (data σ a) ∧ (∃ f, intact (data σ a) f) ∧ a.1 o = c ∧
    ∀ b, b ∉ imageOf a.1 → live (data σ a) (a.2 b) = false

def goodWires (o : I) (c : B) := univ.filter (eligible σ o c)

theorem eligibleCount (o : I) (c : B) (a : Obs I J B) (H : ℕ) :
    (((goodWires σ o c).filter (fun y => view T y = a)).card * H ^ Fintype.card I) ≤
      weighted H (imageOf a.1) (active σ) a.2 := by
  let S := (goodWires σ o c).filter (fun y => view T y = a)
  by_cases h : S.Nonempty
  · obtain ⟨z,hz⟩ := h
    obtain ⟨hgood, he⟩ := mem_filter.mp hz
    have hi : Function.Injective z.1 := fun _ _ e => ((mem_filter.mp hgood).2).1.2 e
    have hu : (imageOf a.1).card = Fintype.card I := by
      rw [← (subsetView T he).1]
      exact (card_image_of_injective _ hi).trans
        card_univ
    rw [weighted, hu, Nat.mul_comm]
    apply Nat.mul_le_mul_left
    refine card_le_card_of_injOn Prod.snd ?_ ?_
    · intro y hy
      obtain ⟨mem, eq⟩ := mem_filter.mp hy
      obtain ⟨_, ⟨f,hf⟩, _⟩ := (mem_filter.mp mem).2
      obtain ⟨hg, hfib⟩ := subsetView T eq
      apply Fintype.mem_piFinset.mpr
      intro b
      have line := Fintype.mem_piFinset.mp hfib b
      unfold restricted
      split
      next hb =>
        refine mem_inter.mpr ⟨line, ?_⟩
        rw [← hg] at hb
        obtain ⟨j, _, rfl⟩ := mem_image.mp hb
        exact mem_filter.mpr ⟨mem_univ _, of_decide_eq_true (point _ hf j)⟩
      next => exact line
    · intro x hx y hy e
      exact Prod.ext (((subsetView T (mem_filter.mp hx).2).1).trans
        ((subsetView T (mem_filter.mp hy).2).1).symm) e
  · have he := not_nonempty_iff_eq_empty.mp h
    change S.card * _ ≤ _
    simp [he]

#print axioms fiber
#print axioms determined
#print axioms failure_iff
#print axioms totalCount
#print axioms eligibleCount
end
end SingleUse
