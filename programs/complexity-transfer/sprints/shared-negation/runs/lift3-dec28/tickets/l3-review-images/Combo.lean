import Transition

/-!
The old input is a pair of image and auxiliary vectors. At fixed destination
list, 'bare' says that the OLD auxiliary part is zero. The new column and
new auxiliary value are inserted by adding a single offset. 'want' can test
the new equation and one outgoing bit, with any new labelling.
-/
namespace ImageReview
open JoinedWeights MiddleCheck
variable {I F W L N K J B : Type*}
  [AddCommGroup F] [AddCommGroup W] [AddCommGroup L]
abbrev Vec (I F : Type*) := I → F

def shared (t : N → Rows I F L) (start : N) (terms : B → List N)
    (b : B) (a : N) :=
  addRows (foldRows t start (terms b)) (t a)

def offered (pool : Finset J) (t : K → J → N → Rows I F L)
    (start : N) (terms : B → List N) (a : N)
    (test : B → (I → F → Prop) → Prop) :=
  ∃ k, wins pool fun j => ∃ b, emit (shared (t k j) start terms b a) (test b)

def possible (U : AddSubgroup (Vec I F)) (bare : Vec I F → Prop)
    (shift : B → Vec I F) (A : Vec I F →+ W) (R : W) (want : Vec I F → Prop) :=
  ∃ y, (∃ b x, x ∈ U ∧ bare x ∧ y = x + shift b) ∧ A y = R ∧ want y

variable [Nonempty I] {U : AddSubgroup (Vec I F)} {pool : Finset J}
  {t : K → J → N → Rows I F L} {ops : K → Vec I F →+ W} {labels : J → Vec I F →+ L}
  {start a : N} {terms : B → List N} {rhs : N → W} {test : B → (I → F → Prop) → Prop}
  {bare want : Vec I F → Prop} {shift : B → Vec I F} {A : Vec I F →+ W}
  (agree : ∀ k x, bare x → ops k x = A x)
  (corr : ∀ b, total rhs start (terms b) = -A (shift b))
  (spec : ∀ b, reads (test b) (fun x => bare x ∧ want (x + shift b)))
  (ok : ∀ k, wins pool fun j => good U (ops k) (labels j))
  (upper : ∀ k j n, below (t k j n) (ideal U (ops k) (labels j) (rhs n)))

omit [Nonempty I] in
include agree corr in
theorem translate (k : K) (b : B) (a : N) (x : Vec I F) (hx : bare x) :
    ops k x = total rhs start (terms b) + rhs a ↔ A (x+shift b) = rhs a := by
  rw [agree k x hx, corr, map_add, add_comm (-A (shift b)), ← sub_eq_add_neg,
    eq_sub_iff_add_eq]

include agree corr spec ok upper in
theorem protects (sent : offered pool t start terms a test) :
    possible U bare shift A (rhs a) want := by
  obtain ⟨k,votes⟩ := sent
  refine voteUpper pool _ _ (ok k) _ ?_ votes
  rintro j gj ⟨b,read⟩
  have upperSum := addUpper (foldUpper (upper k j) start (terms b)) (upper k j a)
  obtain ⟨x,hx,ax,hbare,hbit⟩ := emitUpper gj upperSum (spec b) read
  exact ⟨x + shift b, ⟨b,x,hx,hbare,rfl⟩,
    (translate agree corr k b a x hbare).mp ax, hbit⟩

include agree corr spec ok upper in
theorem delivers (k : K) (supply : ∀ n, ∃ x ∈ U, ops k x = rhs n)
    (lower : ∀ j n, below (ideal U (ops k) (labels j) (rhs n)) (t k j n))
    (needed : possible U bare shift A (rhs a) want) :
    offered pool t start terms a test := by
  obtain ⟨y,⟨b,x,hx,hbare,rfl⟩,ax,hbit⟩ := needed
  refine ⟨k,voteLower pool _ _ (ok k) _ ?_ hbit⟩
  intro j gj h
  have upperSum := addUpper (foldUpper (upper k j) start (terms b)) (upper k j a)
  have lowerSum := addLower (foldLower (lower j) supply start (terms b))
    (lower j a) (supply a)
  exact ⟨b,emitLower gj upperSum lowerSum (spec b) x hx
    ((translate agree corr k b a x hbare).mpr ax) ⟨hbare,h⟩⟩

/-- Incoming-column and final queries use all coordinate flags at a single
    label, with the auxiliary position fixed to zero. -/
def query (v : Vec I F) (voters : Finset J) (data : K → J → N → Rows I F L)
    (zero : N) (pieces : List N) :=
  ∃ k, wins voters fun j => ∃ h, ∀ i, foldRows (data k j) zero pieces h i (v i)

include ok upper in
theorem memberUpper {v : Vec I F} {pieces : List N}
    (hit : query v pool t start pieces) : v ∈ U := by
  obtain ⟨k,w⟩ := hit
  refine voteUpper pool _ _ (ok k) _ ?_ w
  rintro j goodMap ⟨h,all⟩
  obtain ⟨x,hx,_,_,same⟩ := readRow goodMap
    (foldUpper (upper k j) start pieces) h (fun i => ⟨_,all i⟩)
  have eq : x = v := funext fun i => (same i _).mp (all i)
  rwa [← eq]

omit [Nonempty I] in
include ok in
theorem memberLower {v : Vec I F} {pieces : List N}
    (k : K) (supply : ∀ n, ∃ x ∈ U, ops k x = rhs n)
    (lower : ∀ j n, below (ideal U (ops k) (labels j) (rhs n)) (t k j n))
    (eq : ops k v = total rhs start pieces) (hv : v ∈ U) :
    query v pool t start pieces := by
  refine ⟨k,voteLower pool _ _ (ok k) _ ?_ hv⟩
  intro j _ h
  exact ⟨labels j v, fun i =>
    foldLower (lower j) supply start pieces _ _ _ ⟨v,h,eq,rfl,rfl⟩⟩

#print axioms memberUpper
#print axioms memberLower
#print axioms translate
#print axioms protects
#print axioms delivers
end ImageReview
