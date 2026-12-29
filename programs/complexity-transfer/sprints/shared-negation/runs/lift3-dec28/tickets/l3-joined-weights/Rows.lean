import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Data.Finset.Card

/- For a nonempty coordinate set the OR of the two value flags at one
   fixed coordinate serves as the presence bit in a complete row. -/
namespace JoinedWeights
variable {I F K W : Type*} [AddCommGroup F] [AddCommGroup K] [AddCommGroup W]
abbrev Rows (I F K : Type*) := K → I → F → Prop

def complete (p : I → F → Prop) : Prop := ∀ i, ∃ a, p i a

def ideal (U : AddSubgroup (I → F)) (A : (I → F) →+ W)
    (H : (I → F) →+ K) (r : W) : Rows I F K :=
  fun h i a => ∃ x ∈ U, A x = r ∧ H x = h ∧ x i = a

def good (U : AddSubgroup (I → F)) (A : (I → F) →+ W)
    (H : (I → F) →+ K) : Prop :=
  ∀ x ∈ U, A x = 0 → H x = 0 → x = 0

def below (p q : Rows I F K) := ∀ h i a, p h i a → q h i a

/-- Every retained pair must have complete rows at both input labels. -/
def addRows (p q : Rows I F K) : Rows I F K :=
  fun h i a => ∃ h₁ h₂, h₁ + h₂ = h ∧ complete (p h₁) ∧ complete (q h₂) ∧
    ∃ s t, p h₁ i s ∧ q h₂ i t ∧ s + t = a

variable {U : AddSubgroup (I → F)} {A : (I → F) →+ W}
  {H : (I → F) →+ K} {p q : Rows I F K} {r s : W}

theorem sameFiber (ok : good U A H) {x y : I → F}
    (hx : x ∈ U) (hy : y ∈ U) (a : A x = A y) (b : H x = H y) : x = y := by
  apply sub_eq_zero.mp
  exact ok _ (U.sub_mem hx hy) (by rw [map_sub, a, sub_self])
    (by rw [map_sub, b, sub_self])

/-- A different witness for every entry suffices. At a good label map
    all coordinates of a complete row describe the same actual point. -/
theorem readRow [Nonempty I] (ok : good U A H) (up : below p (ideal U A H r))
    (h : K) (all : complete (p h)) :
    ∃ x ∈ U, A x = r ∧ H x = h ∧ ∀ i a, p h i a ↔ x i = a := by
  obtain ⟨i⟩ := ‹Nonempty I›
  obtain ⟨v,hv⟩ := all i
  obtain ⟨x,hx,ax,bx,_⟩ := up h i v hv
  have unique : ∀ j a, p h j a → x j = a := by
    intro j a ha
    obtain ⟨y,hy,ay,by',ey⟩ := up h j a ha
    have e := sameFiber ok hx hy (ax.trans ay.symm) (bx.trans by'.symm)
    exact e.symm ▸ ey
  refine ⟨x,hx,ax,bx,fun j a => ⟨unique j a,?_⟩⟩
  intro ha
  obtain ⟨b,hb⟩ := all j
  exact (ha.symm.trans (unique j b hb)).symm ▸ hb

/-- Linear labels preserve the entrywise upper bound under convolution.
    No injectivity or correctness outside the two input upper bounds is used here. -/
theorem addUpper (hp : below p (ideal U A H r)) (hq : below q (ideal U A H s)) :
    below (addRows p q) (ideal U A H (r+s)) := by
  rintro h i a ⟨u,v,uv,_,_,b,c,pb,qc,bc⟩
  obtain ⟨x,hx,ax,bx,ex⟩ := hp u i b pb
  obtain ⟨y,hy,ay,by',ey⟩ := hq v i c qc
  refine ⟨x+y,U.add_mem hx hy,?_,?_,?_⟩
  · rw [map_add,ax,ay]
  · rw [map_add,bx,by',uv]
  · change x i + y i = a
    rw [ex,ey,bc]

/-- If the next summand has a preimage, every desired total decomposes.
    The first term, including a zero RHS, absorbs the kernel freedom. -/
theorem addLower (hp : below (ideal U A H r) p) (hq : below (ideal U A H s) q)
    (onto : ∃ y ∈ U, A y = s) : below (ideal U A H (r+s)) (addRows p q) := by
  rintro h i a ⟨x,hx,ax,bx,ex⟩
  obtain ⟨y,hy,ay⟩ := onto
  have au : A (x-y) = r := by rw [map_sub,ax,ay,add_sub_cancel_right]
  have left : ∀ j, p (H (x-y)) j ((x-y) j) :=
    fun j => hp _ _ _ ⟨_,U.sub_mem hx hy,au,rfl,rfl⟩
  have right : ∀ j, q (H y) j (y j) :=
    fun j => hq _ _ _ ⟨_,hy,ay,rfl,rfl⟩
  refine ⟨H (x-y),H y,?_,fun j => ⟨_,left j⟩,fun j => ⟨_,right j⟩,
    _,_,left i,right i,?_⟩
  · rw [map_sub, sub_add_cancel,bx]
  · change x i - y i + y i = a
    rw [sub_add_cancel,ex]

/-- This is an actual bitwise majority, with no vector or index chosen. -/
def wins {J : Type*} (pool : Finset J) (f : J → Prop) :=
  ∃ t : Finset J, t ⊆ pool ∧ pool.card < 2*t.card ∧ ∀ j ∈ t, f j

theorem vote {J : Type*} (pool : Finset J) (f valid : J → Prop)
    (cert : wins pool valid) (bit : Prop) (same : ∀ j, valid j → (f j ↔ bit)) :
    wins pool f ↔ bit := by
  classical
  obtain ⟨s,hs,ms,vs⟩ := cert
  constructor
  · rintro ⟨t,ht,mt,vt⟩
    have sub : s ∪ t ⊆ pool := Finset.union_subset hs ht
    have h := Finset.card_le_card sub
    have sum := Finset.card_union_add_card_inter s t
    have non : 0 < (s ∩ t).card := by omega
    obtain ⟨i,hi⟩ := Finset.card_pos.mp non
    obtain ⟨is',it⟩ := Finset.mem_inter.mp hi
    exact (same i (vs i is')).mp (vt i it)
  · intro hb
    exact ⟨s,hs,ms,fun i hi => (same i (vs i hi)).mpr hb⟩

/-- The soundness use of a vote does not need agreement on occupied rows. -/
theorem voteUpper {J : Type*} (pool : Finset J) (f valid : J → Prop)
    (cert : wins pool valid) (bit : Prop) (up : ∀ j, valid j → f j → bit) :
    wins pool f → bit := by
  intro hw
  by_contra no
  exact (vote pool f valid cert False (fun j hj =>
    ⟨fun h => no (up j hj h), False.elim⟩)).mp hw

theorem voteLower {J : Type*} (pool : Finset J) (f valid : J → Prop)
    (cert : wins pool valid) (bit : Prop) (lo : ∀ j, valid j → bit → f j) :
    bit → wins pool f := by
  rintro hb
  obtain ⟨s,hs,ms,vs⟩ := cert
  exact ⟨s,hs,ms,fun j hj => lo j (vs j hj) hb⟩

#print axioms voteUpper
#print axioms voteLower
#print axioms sameFiber
#print axioms readRow
#print axioms addUpper
#print axioms addLower
#print axioms vote
end JoinedWeights
