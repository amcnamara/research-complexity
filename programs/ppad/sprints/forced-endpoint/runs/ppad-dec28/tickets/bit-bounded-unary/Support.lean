import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic

/-! The read-once structure of an arbitrary admissible pair, in unary normal
form with offsets and essential names. -/
namespace Support
open Finset
open scoped Classical

variable {I : Type} [Fintype I]
abbrev Bits (I : Type) := I → Bool
abbrev Wire (I : Type) := I → Option I

def zero : Bits I := fun _ => false
def move (f : Wire I) (v : Bits I) : Bits I := fun i => (f i).elim false v
def once (f : Wire I) := ∀ i j k, f i = some k → f j = some k → i = j
def reads (f : Wire I) (i : I) := ∃ j, f j = some i
def apart (f g : Wire I) := ∀ i, reads f i → reads g i → False

noncomputable def supp (v : Bits I) := univ.filter (fun i => v i)
noncomputable def wt (v : Bits I) := (supp v).card

variable (f g : Wire I) (u : Bits I)

theorem transport (v : Bits I) :
    (supp (move f v)).image f ⊆ (supp v).image some := by
  intro a ha
  obtain ⟨i, hi, rfl⟩ := mem_image.mp ha
  have e := (mem_filter.mp hi).2
  cases h : f i with
  | none => simp [move, h] at e
  | some j =>
    refine mem_image.mpr ⟨j, mem_filter.mpr ⟨mem_univ j, ?_⟩, rfl⟩
    simpa [move, h] using e

theorem noLoss (v : Bits I) (hf : once f) :
    ((supp (move f v)).image f).card = wt (move f v) := by
  apply card_image_of_injOn
  intro i hi j _ e
  have p := (mem_filter.mp hi).2
  cases h : f i with
  | none => simp [move, h] at p
  | some k => exact hf i j k h (e.symm.trans h)

theorem contract (v : Bits I) (hf : once f) : wt (move f v) ≤ wt v := by
  rw [← noLoss f v hf]
  exact (card_le_card (transport f v)).trans card_image_le

theorem consumed (v : Bits I) (hf : once f) (e : wt v ≤ wt (move f v))
    (i : I) (h : v i = true) : reads f i := by
  have eq := eq_of_subset_of_card_le (transport f v)
    (card_image_le.trans (e.trans_eq (noLoss f v hf).symm))
  have mem : some i ∈ (supp v).image some := mem_image_of_mem some (mem_filter.mpr ⟨mem_univ i, h⟩ : i ∈ supp v)
  rw [← eq] at mem
  obtain ⟨j, _, hj⟩ := mem_image.mp mem
  exact ⟨j, hj⟩

def s (v : Bits I) : Bits I := fun j => u j ^^ move f v j
def tail (v : Bits I) := move g (s f u v) = v
def head (v : Bits I) := s f u (move g v) = v
def endpt (v : Bits I) := v ≠ zero ∧
  ((tail f g u v ∧ ¬ head f g u v) ∨ (head f g u v ∧ ¬ tail f g u v))

omit [Fintype I] in
theorem killed (gu : move g u = zero) (i : I) (rd : reads g i) : u i = false := by
  obtain ⟨j, e⟩ := rd
  have a := congrFun gu j
  simpa [move, e, zero] using a

omit [Fintype I] in
theorem linear (gu : move g u = zero) (v : Bits I) (t : tail f g u v) :
    move g (move f v) = v := by
  refine Eq.trans ?_ t
  funext j
  cases h : g j with
  | none => simp [move, h]
  | some i =>
    have hu := killed g u gu i ⟨j,h⟩
    simp [move, h, s, hu]

theorem supports (hf : once f) (hg : once g) (gu : move g u = zero)
    (v : Bits I) (t : tail f g u v) :
    (∀ i, v i = true → reads f i) ∧ (∀ i, move f v i = true → reads g i) := by
  have eq := linear f g u gu v t
  have le := contract g (move f v) hg
  rw [eq] at le
  exact ⟨consumed f v hf le, consumed g (move f v) hg (by rw [eq]; exact contract f v hf)⟩

theorem retained (hf : once f) (hg : once g) (gu : move g u = zero)
    (v : Bits I) (t : tail f g u v) (i : I) (hu : u i = true) :
    s f u v i = true := by
  have e : move f v i = false := by
    apply Bool.eq_false_iff.mpr
    intro e
    exact Bool.noConfusion (hu.symm.trans (killed g u gu i ((supports f g u hf hg gu v t).2 i e)))
  simp [s, hu, e]

theorem onlyMiddle (hf : once f) (hg : once g) (dis : apart f g)
    (gu : move g u = zero) (v : Bits I) (t : tail f g u v) (h : head f g u v) :
    v = u := by
  let x := move g v
  have hx : tail f g u x := congrArg (move g) h
  have eq : move f x = zero := by
    funext i
    apply Bool.eq_false_iff.mpr
    intro e
    have rd := (supports f g u hf hg gu x hx).2 i e
    have a : v i = true := by
      have b : s f u x i = v i := congrFun h i
      rw [← b, s, killed g u gu i rd, e]
      rfl
    exact dis i ((supports f g u hf hg gu v t).1 i a) rd
  have hu : s f u x = u := by funext i; simp [s, eq, zero]
  exact h.symm.trans hu

omit [Fintype I] in
theorem nextHead (v : Bits I) (t : tail f g u v) : head f g u (s f u v) :=
  congrArg (s f u) t

omit [Fintype I] in
theorem nonzero (nz : u ≠ zero) (v : Bits I)
    (h : head f g u v) : v ≠ zero := by
  intro e
  subst v
  have gz : move g (zero : Bits I) = zero := by
    funext i
    cases he : g i <;> simp [move, he, zero]
  apply nz
  have fz : move f (zero : Bits I) = zero := by
    funext i
    cases he : f i <;> simp [move, he, zero]
  unfold head at h
  rw [gz] at h
  have eq : s f u zero = u := by funext i; simp [s, fz, zero]
  exact eq.symm.trans h

theorem sink (hf : once f) (hg : once g) (dis : apart f g)
    (gu : move g u = zero) (nz : u ≠ zero) :
    ∃ v, endpt f g u v ∧ ¬ tail f g u v ∧
      (v = u ∨ (tail f g u u ∧ v = s f u u)) := by
  by_cases t : tail f g u u
  · have h := nextHead f g u u t
    have nt : ¬ tail f g u (s f u u) := by
      intro tv
      have e := onlyMiddle f g u hf hg dis gu _ tv h
      have eq : move g (s f u u) = u := t
      rw [e, gu] at eq
      exact nz eq.symm
    exact ⟨_, ⟨nonzero f g u nz _ h, Or.inr ⟨h, nt⟩⟩, nt, Or.inr ⟨t,rfl⟩⟩
  · have h : head f g u u := by
      unfold head
      rw [gu]
      funext i
      cases e : f i <;> simp [s, move, e, zero]
    exact ⟨u, ⟨nz, Or.inr ⟨h,t⟩⟩, t, Or.inl rfl⟩

theorem pathOnly (hf : once f) (hg : once g) (dis : apart f g)
    (gu : move g u = zero) (nz : u ≠ zero)
    (unique : ∀ a b, endpt f g u a → endpt f g u b → a = b)
    (v : Bits I) (t : tail f g u v) : v = zero ∨ v = u := by
  by_cases e : v = zero
  · exact Or.inl e
  by_cases h : head f g u v
  · exact Or.inr (onlyMiddle f g u hf hg dis gu v t h)
  obtain ⟨w, ep, nt, _⟩ := sink f g u hf hg dis gu nz
  have eq := unique v w ⟨e,Or.inl ⟨t, h⟩⟩ ep
  exact False.elim (nt (eq ▸ t))

theorem redStaysRed (hf : once f) (hg : once g) (dis : apart f g)
    (gu : move g u = zero) (nz : u ≠ zero) (i : I) (red : u i = true) :
    ∃ v, endpt f g u v ∧ v i = true := by
  obtain ⟨v, ep, _, rfl|⟨t, rfl⟩⟩ := sink f g u hf hg dis gu nz
  · exact ⟨_, ep, red⟩
  · exact ⟨_, ep, retained f g u hf hg gu u t i red⟩

/-- At least two allowed endpoints and agreement on one bit already
determine that bit from the very first successor. -/
theorem commonMultiple (hf : once f) (hg : once g) (dis : apart f g)
    (gu : move g u = zero) (nz : u ≠ zero) (i : I) (c : Bool)
    (same : ∀ v, endpt f g u v → v i = c)
    (many : ∃ v w, endpt f g u v ∧ endpt f g u w ∧ v ≠ w) :
    u i = c := by
  rcases sink f g u hf hg dis gu nz with ⟨v, hv, _, rfl|⟨tu, rfl⟩⟩
  · exact same _ hv
  by_cases hu : u i = true
  · exact hu.trans ((retained f g u hf hg gu u tu i hu).symm.trans (same _ hv))
  have blue := Bool.eq_false_iff.mpr hu
  apply Classical.byContradiction
  intro h
  have red : c = true := by
    cases c
    · exact False.elim (h blue)
    · rfl
  have gain : move f u i = true := by
    have e := (same _ hv).trans red
    simpa [s, blue] using e
  have rd := (supports f g u hf hg gu u tu).2 i gain
  have unique (a : Bits I) (ep : endpt f g u a) : a = s f u u := by
    have aRed := (same _ ep).trans red
    rcases ep.2 with ⟨ta,_⟩|⟨ha,_⟩
    · exact False.elim (dis i ((supports f g u hf hg gu a ta).1 i aRed) rd)
    have t : tail f g u (move g a) := congrArg (move g) ha
    have nn : move g a ≠ zero := by
      intro e
      have eq : a = u := by
        rw [← ha, e]
        funext j
        cases hj : f j <;> simp [s, move, hj, zero]
      exact hu (eq ▸ aRed)
    have hd : head f g u (move g a) := by
      apply Classical.byContradiction
      intro bad
      have ep' : endpt f g u (move g a) := ⟨nn, Or.inl ⟨t,bad⟩⟩
      exact dis i ((supports f g u hf hg gu _ t).1 i ((same _ ep').trans red)) rd
    exact (Eq.symm ha).trans (congrArg (s f u) (onlyMiddle f g u hf hg dis gu _ t hd))
  obtain ⟨a, b, ea, eb, ne⟩ := many
  exact ne ((unique a ea).trans (unique b eb).symm)

#print axioms commonMultiple
#print axioms retained
#print axioms onlyMiddle
#print axioms sink
#print axioms pathOnly
#print axioms redStaysRed
end Support
