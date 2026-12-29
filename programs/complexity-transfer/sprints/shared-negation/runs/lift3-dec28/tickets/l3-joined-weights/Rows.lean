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

namespace JoinedWeights
variable {I F K W : Type*} [AddCommGroup F] [AddCommGroup K] [AddCommGroup W]
variable {U : AddSubgroup (I → F)} {A : (I → F) →+ W} {H : (I → F) →+ K}

/-- The chain adds the names after the first in reverse list order. -/
def chain (p : W → Rows I F K) (r : W) : List W → Rows I F K
  | [] => p r
  | a :: l => addRows (chain p r l) (p a)

theorem chainUpper {p : W → Rows I F K} {r : W} {l : List W}
    (up : ∀ a ∈ r :: l, below (p a) (ideal U A H a)) :
    below (chain p r l) (ideal U A H (r + l.sum)) := by
  induction l with
  | nil =>
    simpa [chain] using up r (by simp)
  | cons a l ih =>
    have tail := ih (fun b hb => up b (by simp at hb ⊢; tauto))
    have eq : r + (a :: l).sum = (r + l.sum) + a := by
      rw [List.sum_cons, add_comm a, add_assoc]
    rw [chain, eq]
    exact addUpper tail (up a (by simp))

theorem chainLower {p : W → Rows I F K} {r : W} {l : List W}
    (lo : ∀ a ∈ r :: l, below (ideal U A H a) (p a))
    (onto : ∀ a, ∃ y ∈ U, A y = a) :
    below (ideal U A H (r + l.sum)) (chain p r l) := by
  induction l with
  | nil =>
    simpa [chain] using lo r (by simp)
  | cons a l ih =>
    have tail := ih (fun b hb => lo b (by simp at hb ⊢; tauto))
    have eq : r + (a :: l).sum = (r + l.sum) + a := by
      rw [List.sum_cons, add_comm a, add_assoc]
    rw [chain, eq]
    exact addLower tail (lo a (by simp)) (onto a)

/-- A reader for one outgoing flag can behave arbitrarily on a collision.
    On a complete row with a unique choice it must agree with the vector test. -/
def reads (reader : (I → F → Prop) → Prop) (test : (I → F) → Prop) : Prop :=
  ∀ x, reader (fun i a => x i = a) ↔ test x

def emit (p : Rows I F K) (reader : (I → F → Prop) → Prop) : Prop :=
  ∃ h, complete (p h) ∧ reader (p h)

variable [Nonempty I] {p : Rows I F K} {r : W}
  {reader : (I → F → Prop) → Prop} {test : (I → F) → Prop}

theorem emitUpper (ok : good U A H) (up : below p (ideal U A H r))
    (spec : reads reader test) (f : emit p reader) :
    ∃ x ∈ U, A x = r ∧ test x := by
  obtain ⟨h,ch,rh⟩ := f
  obtain ⟨x,hx,ax,_,pure⟩ := readRow ok up h ch
  have e : p h = fun i a => x i = a := funext fun i => funext fun a => propext (pure i a)
  rw [e] at rh
  exact ⟨x,hx,ax,(spec x).mp rh⟩

theorem emitLower (ok : good U A H) (up : below p (ideal U A H r))
    (lo : below (ideal U A H r) p) (spec : reads reader test)
    (x : I → F) (hx : x ∈ U) (ax : A x = r) (tx : test x) : emit p reader := by
  have all : ∀ i, p (H x) i (x i) := fun i => lo _ _ _ ⟨x,hx,ax,rfl,rfl⟩
  have ch : complete (p (H x)) := fun i => ⟨_,all i⟩
  obtain ⟨y,hy,ay,by',pure⟩ := readRow ok up (H x) ch
  have e := sameFiber ok hy hx (ay.trans ax.symm) by'
  subst y
  refine ⟨H x,ch,?_⟩
  have eq : p (H x) = fun i a => x i = a := funext fun i => funext fun a => propext (pure i a)
  rw [eq]
  exact (spec x).mpr tx

variable {J L Z : Type*}
/-- A fixed destination bit. The OR over new values z and all old labels
    is INSIDE each ballot. The OR over old auxiliary choices is outside. -/
def transition (pool : Finset L) (data : J → L → W → Rows I F K)
    (r : W) (terms : Z → List W) (read : Z → (I → F → Prop) → Prop) : Prop :=
  ∃ j, wins pool fun l => ∃ z, emit (chain (data j l) r (terms z)) (read z)

variable {pool : Finset L} {data : J → L → W → Rows I F K}
  {ops : J → (I → F) →+ W} {maps : L → (I → F) →+ K}
  {terms : Z → List W} {read : Z → (I → F → Prop) → Prop}
  {accept : Z → (I → F) → Prop}

theorem transitionUpper
    (cert : ∀ j, wins pool fun l => good U (ops j) (maps l))
    (up : ∀ j l z, ∀ a ∈ r :: terms z, below (data j l a) (ideal U (ops j) (maps l) a))
    (spec : ∀ z, reads (read z) (accept z)) (bit : transition pool data r terms read) :
    ∃ j z, ∃ x ∈ U, ops j x = r + (terms z).sum ∧ accept z x := by
  obtain ⟨j,b⟩ := bit
  refine ⟨j,voteUpper pool _ _ (cert j) _ ?_ b⟩
  rintro l ok ⟨z,hit⟩
  exact ⟨z,emitUpper ok (chainUpper (up j l z)) (spec z) hit⟩

theorem transitionLower (j : J)
    (cert : wins pool fun l => good U (ops j) (maps l))
    (onto : ∀ a, ∃ x ∈ U, ops j x = a)
    (z : Z) (up : ∀ l, ∀ a ∈ r :: terms z, below (data j l a) (ideal U (ops j) (maps l) a))
    (lo : ∀ l, ∀ a ∈ r :: terms z, below (ideal U (ops j) (maps l) a) (data j l a))
    (spec : reads (read z) (accept z)) (x : I → F)
    (hx : x ∈ U) (ax : ops j x = r + (terms z).sum) (tx : accept z x) :
    transition pool data r terms read := by
  refine ⟨j,voteLower pool _ _ cert _ ?_ tx⟩
  intro l ok yes
  exact ⟨z,emitLower ok (chainUpper (up l)) (chainLower (lo l) onto) spec x hx ax yes⟩

#print axioms chainUpper
#print axioms chainLower
#print axioms emitUpper
#print axioms emitLower
#print axioms transitionUpper
#print axioms transitionLower
end JoinedWeights
