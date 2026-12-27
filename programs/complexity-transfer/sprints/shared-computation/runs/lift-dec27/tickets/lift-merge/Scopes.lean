import Unrestricted

/-! Charge a family of address patterns in a lifted violation relation.
The rows can be correlated. Only the availability of off-scope addresses,
not probabilities, enters the sufficient condition. -/

namespace MergeCharge.Scopes
open scoped Classical
noncomputable section

variable {A I M C E J T : Type}

abbrev Tables (I M : Type) := I → M → Bool

/-- Each label is falsified by matching a bit pattern on a fixed scope.
The type E indexes any collection of distinct attained (label, address) pairs.
For each selected pair e and every pattern f of a different label, the
fiber of f must leave some coordinate of e outside f able to avoid e. -/
structure Scheme (A I M C E : Type) where
  address : A → I → M
  scope : C → I → Prop
  bits : C → I → Bool
  witness : C → I → Bool
  single : ∀ c d, (∀ i, scope d i → witness c i = bits d i) ↔ d = c
  label : E → C
  row : E → A
  distinct : ∀ e f, label e = label f →
    (∀ i, scope (label e) i → address (row e) i = address (row f) i) → e = f
  selected : E → Prop
  free : ∀ e f, selected e → label f ≠ label e →
    ∃ i a, scope (label e) i ∧ ¬ scope (label f) i ∧
      (∀ j, scope (label f) j → address a j = address (row f) j) ∧
      address a i ≠ address (row e) i

variable (S : Scheme A I M C E)

def test (e : E) (a : A) (b : Tables I M) :=
  (∀ i, S.scope (S.label e) i → S.address a i = S.address (S.row e) i) ∧
  (∀ i, b i (S.address a i) = S.witness (S.label e) i) ∧
  (∀ i, S.scope (S.label e) i → ∀ x, b i x = S.bits (S.label e) i →
    x = S.address (S.row e) i)

def table (f : E) (a : A) (extra : C) : Tables I M :=
  fun i x => if x = S.address a i then S.witness (S.label f) i
    else if S.scope (S.label f) i then !S.bits (S.label f) i else !S.bits extra i

theorem make (f : E) (a : A) (extra : C)
    (h : ∀ i, S.scope (S.label f) i → S.address a i = S.address (S.row f) i) :
    test S f a (table S f a extra) := by
  refine ⟨h,fun i => by simp [table],?_⟩
  intro i hi x hx
  by_contra ne
  simp [table,hi,h i hi,ne] at hx

theorem avoid {e f : E} (he : S.selected e) (ne : f ≠ e) :
    ∃ a b, test S f a b ∧ ∃ i, S.scope (S.label e) i ∧
      S.address a i ≠ S.address (S.row e) i ∧
      b i (S.address (S.row e) i) ≠ S.bits (S.label e) i := by
  by_cases eq : S.label f = S.label e
  · have diff : ∃ i, S.scope (S.label e) i ∧
        S.address (S.row f) i ≠ S.address (S.row e) i := by
      by_contra h
      apply ne
      apply S.distinct _ _ eq
      intro i hi
      by_contra bad
      exact h ⟨i,eq ▸ hi,bad⟩
    obtain ⟨i,hi,di⟩ := diff
    refine ⟨_,_,make S f (S.row f) (S.label e) (fun _ _ => rfl),i,hi,di,?_⟩
    simp [table,eq,hi,Ne.symm di]
  obtain ⟨i,a,hi,ho,agree,diff⟩ := S.free e f he eq
  refine ⟨_,_,make S f a (S.label e) agree,i,hi,diff,?_⟩
  simp [table,ho,Ne.symm diff]

abbrev Protocol (A I M J T : Type) := Cover J T A (Tables I M)
variable {D : Protocol A I M J T} {out : T → C}

def valid (D : Protocol A I M J T) (out : T → C) :=
  ∀ t a b, D.mem (.inr t) a b →
    ∀ i, S.scope (out t) i → b i (S.address a i) = S.bits (out t) i

def meets (D : Protocol A I M J T) (t : T) (e : E) :=
  ∃ a b, test S e a b ∧ D.mem (.inr t) a b

theorem fixes (ok : valid S D out) {t : T} {e : E} (me : meets S D t e) :
    out t = S.label e ∧ ∀ a b, D.mem (.inr t) a b →
      ∀ i, S.scope (S.label e) i → S.address a i = S.address (S.row e) i ∧
        b i (S.address (S.row e) i) = S.bits (S.label e) i := by
  obtain ⟨x,y,p,h⟩ := me
  have eq := (S.single (S.label e) (out t)).mp fun i hi =>
    (p.2.1 i).symm.trans (ok t x y h i hi)
  refine ⟨eq,?_⟩
  intro a b ab i hi
  have ay := ok t a y (D.cross _ _ _ _ _ ab h)
  have xb := ok t x b (D.cross _ _ _ _ _ h ab)
  rw [eq] at ay xb
  refine ⟨p.2.2 i hi _ (ay i hi),?_⟩
  rw [← p.1 i hi]
  exact xb i hi

variable [Nonempty E]

def tests (ok : valid S D out) : D.Tests E where
  pair := test S
  somePair := fun f => ⟨_,_,make S f (S.row f) (S.label f) (fun _ _ => rfl)⟩
  tag := fun t => if h : ∃ e, meets S D t e then Classical.choose h else Classical.arbitrary E
  designated := S.selected
  sound := by
    intro e a b t p h
    have me : meets S D t e := ⟨a,b,p,h⟩
    have ex : ∃ f, meets S D t f := ⟨e,me⟩
    rw [dif_pos ex]
    obtain ⟨x,k⟩ := fixes S ok (Classical.choose_spec ex)
    obtain ⟨y,l⟩ := fixes S ok me
    have eq := x.symm.trans y
    exact S.distinct _ _ eq fun i hi =>
      (k a b h i hi).1.symm.trans (l a b h i (eq ▸ hi)).1
  separate := by
    intro e f t ie ne me
    have keep := (fixes S ok (t:=t) (e:=e) me).2
    obtain ⟨a,b,p,i,hi,na,nb⟩ := avoid S ie ne
    exact ⟨a,b,p,fun y h => na (keep a y h i hi).1,
      fun x h => nb (keep x b h i hi).2⟩

variable {F : Frame J T A (Tables I M)}
variable [Fintype J] [Fintype T] [Fintype E] [Nontrivial C]

theorem bound (R : Routing F) (out : T → C)
    (ok : ∀ t a b, F.mem (.inr t) a b →
      ∀ i, S.scope (out t) i → b i (S.address a i) = S.bits (out t) i) :
    let N := (Finset.univ.filter S.selected).card
    let L := Fintype.card E
    L ≤ Fintype.card T ∧
    N + 3*L ≤ 2*Fintype.card J + Fintype.card T + 2 ∧
    4*L + N ≤ 2*(Fintype.card (J ⊕ T) + 1) := by
  obtain ⟨B,pr⟩ := Routing.normalize R
  have root : ∃ j, B.root = Sum.inl j := by
    cases eq : B.root with
    | inl j => exact ⟨j,rfl⟩
    | inr t =>
      obtain ⟨d,ne⟩ := exists_ne (out t)
      let a := S.row (Classical.arbitrary E)
      let b : Tables I M := fun i _ => S.witness d i
      exact False.elim (ne ((S.single d (out t)).mp
        (ok t a b (eq ▸ B.full a b))).symm)
  obtain ⟨j,hj⟩ := root
  have good : valid S (B.reduced pr j hj) (fun t => out t.val) :=
    fun t a b h => ok t.val a b h
  have lo := Cover.bound (tests S good)
  have card : Cover.count (tests S good) = (Finset.univ.filter S.selected).card := rfl
  have lj : Fintype.card B.Inner ≤ Fintype.card J := Fintype.card_subtype_le _
  have lt : Fintype.card B.Sink ≤ Fintype.card T := Fintype.card_subtype_le _
  dsimp only
  rw [Fintype.card_sum,card] at lo
  rw [Fintype.card_sum]
  omega

#print axioms MergeCharge.Scopes.bound
end
end MergeCharge.Scopes
