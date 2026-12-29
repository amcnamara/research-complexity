import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Subgroup.Finite

/-! Work in the additive group of binary columns (vertex and edge
coordinates). The proof only needs an abelian group. A block can be
covered by a strictly larger test region, overlapping other regions. -/
namespace ProjectionCheck
variable {V B I M : Type} [Fintype V] [Fintype B] [AddCommGroup M]

/-- Each region has a subgroup of available column sums. Its readout
keeps local vertices and internal edges. The complete sum uses all ports. -/
structure Data (V I M : Type) [AddCommGroup M] where
  unit : V → M
  region : I → Set V
  avail : I → AddSubgroup M
  all : AddSubgroup M
  readout : I → M →+ M
  includeLocal : ∀ i, avail i ≤ all
  project : ∀ i x, x ∈ all → ∃ y ∈ avail i, readout i y = readout i x

variable (d : Data V I M)

def target : M := ∑ v, d.unit v

def free : Prop :=
  ∀ i, ∃ y ∈ d.avail i, d.readout i y = d.readout i (target d)

def sealed : Prop :=
  ∀ v, ∃ i, v ∈ d.region i ∧ d.unit v ∈ d.avail i

theorem fullToFree (h : target d ∈ d.all) : free d :=
  fun i => d.project i _ h

theorem sealedToFull (h : sealed d) : target d ∈ d.all := by
  refine d.all.sum_mem ?_
  intro v _
  obtain ⟨i, _, hi⟩ := h v
  exact d.includeLocal i hi

/-- A separate covering region per block suffices. The cut retains
only a block's vertices and its internal edge coordinates. It kills
every external column, including those in the rest of its region. -/
structure Cover (d : Data V I M) (B : Type) [Fintype B] where
  block : B → Finset V
  index : B → I
  cut : B → M →+ M
  covers : ∀ v, ∃ b, v ∈ block b
  inside : ∀ b v, v ∈ block b → v ∈ d.region (index b)
  part : ∀ b, cut b (target d) = ∑ v ∈ block b, d.unit v
  total : ∑ b, cut b (target d) = target d
  reads : ∀ b x, cut b (d.readout (index b) x) = cut b x
  stays : ∀ b x, x ∈ d.all → cut b x ∈ d.avail (index b)

/-- If all free tests pass for a block-supported word, combine
the cut images. No simultaneous choice on intersecting tests is needed. -/
theorem freeToFull (p : Cover d B) (h : free d) : target d ∈ d.all := by
  rw [← p.total]
  refine d.all.sum_mem ?_
  intro b _
  obtain ⟨y, hy, eq⟩ := h (p.index b)
  have t := congrArg (p.cut b) eq
  rw [p.reads, p.reads] at t
  rw [← t]
  exact d.includeLocal _ (p.stays b y (d.includeLocal _ hy))

/-- Each block may lack a zero port at one vertex. For such a
vertex, remove all the other unit vectors from its block sum. -/
theorem fullToSealed (p : Cover d B) (h : target d ∈ d.all)
    (one : ∀ b v w, v ∈ p.block b → w ∈ p.block b → w ≠ v →
      d.unit v ∈ d.avail (p.index b) ∨ d.unit w ∈ d.avail (p.index b)) :
    sealed d := by
  classical
  intro v
  obtain ⟨b, hv⟩ := p.covers v
  refine ⟨p.index b, p.inside b v hv, ?_⟩
  by_contra bad
  have rest : (∑ w ∈ (p.block b).erase v, d.unit w) ∈ d.avail (p.index b) := by
    refine (d.avail _).sum_mem ?_
    intro w hw
    obtain ⟨ne, mem⟩ := Finset.mem_erase.mp hw
    exact (one b v w hv mem ne).resolve_left bad
  have s := p.stays b _ h
  rw [p.part, ← Finset.add_sum_erase _ _ hv] at s
  have u := (d.avail _).sub_mem s rest
  exact bad (by simpa using u)

#print axioms fullToFree
#print axioms sealedToFull
#print axioms freeToFull
#print axioms fullToSealed
end ProjectionCheck
