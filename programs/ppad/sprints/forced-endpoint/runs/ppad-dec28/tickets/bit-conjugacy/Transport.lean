/- Semantic transport and one-edge probes for the forced endpoint bit.
   No counting, locality minimisation or time bound is assumed here. -/
import Init
set_option autoImplicit false
namespace BitConjugacy

variable {V : Type} (z : V) (c : V → Bool) (S P : V → V)

def Source : Prop := P z = z ∧ S z ≠ z ∧ P (S z) = z
def Edge (x y : V) : Prop := S x = y ∧ P y = x
def Answer (x : V) : Prop :=
  x ≠ z ∧ ((P (S x) = x ∧ S (P x) ≠ x) ∨ (S (P x) = x ∧ P (S x) ≠ x))
def Side (b : Bool) : Prop :=
  Source z S P ∧ ∀ x, Answer z S P x → c x = b

structure Rename (V : Type) where
  h : V → V
  g : V → V
  gh (x : V) : g (h x) = x
  hg (x : V) : h (g x) = x

variable (r : Rename V)

def change (r : Rename V) (F : V → V) (x : V) := r.h (F (r.g x))

@[simp] theorem cancel (x y : V) : r.h x = r.h y ↔ x = y := by
  constructor
  · intro e
    simpa only [r.gh] using congrArg r.g e
  · exact congrArg r.h

theorem edge_iff (x y : V) :
    Edge (change r S) (change r P) (r.h x) (r.h y) ↔ Edge S P x y := by
  simp only [Edge, change, r.gh, cancel]

theorem source_iff :
    Source (r.h z) (change r S) (change r P) ↔ Source z S P := by
  simp only [Source, change, r.gh, ne_eq, cancel]

theorem answer_iff (x : V) :
    Answer (r.h z) (change r S) (change r P) (r.h x) ↔ Answer z S P x := by
  simp only [Answer, change, r.gh, ne_eq, cancel]

theorem side_iff (hz : r.h z = z) (hc : ∀ x, c (r.h x) = c x) (b : Bool) :
    Side z c (change r S) (change r P) b ↔ Side z c S P b := by
  have src := source_iff z S P r
  have ans := answer_iff z S P r
  rw [hz] at src ans
  constructor
  · rintro ⟨hs, h⟩
    exact ⟨src.mp hs, fun x hx => (hc x).symm.trans (h _ ((ans x).mpr hx))⟩
  · rintro ⟨hs, h⟩
    refine ⟨src.mpr hs, ?_⟩
    intro y hy
    rw [← r.hg y] at hy ⊢
    exact (hc _).trans (h _ ((ans _).mp hy))

theorem only_answer {v : V} (hv : v ≠ z)
    (one : ∀ x y, Edge S P x y ↔ x = z ∧ y = v) (x : V) :
    Answer z S P x ↔ x = v := by
  constructor
  · rintro ⟨hn, ⟨hout, _⟩ | ⟨hin, _⟩⟩
    · exact (hn ((one x (S x)).mp ⟨rfl, hout⟩).1).elim
    · exact ((one (P x) x).mp ⟨hin, rfl⟩).2
  · rintro rfl
    have e := (one z x).mpr ⟨rfl, rfl⟩
    exact ⟨hv, Or.inr ⟨by rw [e.2, e.1],
      fun ho => hv ((one x (S x)).mp ⟨rfl, ho⟩).1⟩⟩

theorem probe_S (hn : S z ≠ z) :
    Side z c S (fun _ => z) (c (S z)) := by
  have hs : Source z S (fun _ => z) := ⟨rfl, hn, rfl⟩
  have one : ∀ x y, Edge S (fun _ => z) x y ↔ x = z ∧ y = S z := by
    intro x y
    constructor
    · rintro ⟨ey, ex⟩
      change z = x at ex
      exact ⟨ex.symm, ey.symm.trans (congrArg S ex.symm)⟩
    · rintro ⟨rfl, rfl⟩
      exact ⟨rfl, rfl⟩
  exact ⟨hs, fun x hx => congrArg c ((only_answer z S _ hn one x).mp hx)⟩

theorem probe_P {v : V} (hv : v ≠ z) (h0 : P z = z) (hp : P v = z) :
    Side z c (fun _ => v) P (c v) := by
  have hs : Source z (fun _ => v) P := ⟨h0, hv, hp⟩
  have one : ∀ x y, Edge (fun _ => v) P x y ↔ x = z ∧ y = v := by
    intro x y
    constructor
    · rintro ⟨rfl, hx⟩
      exact ⟨hx.symm.trans hp, rfl⟩
    · rintro ⟨rfl, rfl⟩
      exact ⟨rfl, hp⟩
  exact ⟨hs, fun x hx => congrArg c ((only_answer z _ P hv one x).mp hx)⟩

/-- Constant probes alone force the origin and all colours. -/
theorem necessary {w : V} (hw : w ≠ z)
    (pres : ∀ v, v ≠ z →
      Side z c (change r (fun _ => v)) (change r (fun _ => z)) (c v)) :
    r.h z = z ∧ ∀ v, c (r.h v) = c v := by
  have hz : r.h z = z := (pres w hw).1.1
  refine ⟨hz, ?_⟩
  intro v
  by_cases e : v = z
  · rw [e, hz]
  · have hv : r.h v ≠ z := fun he => e ((cancel r v z).mp (he.trans hz.symm))
    apply (pres v e).2
    exact ⟨hv, Or.inr ⟨rfl, fun bad => hv (Eq.trans (Eq.symm bad) hz)⟩⟩

#print axioms edge_iff
#print axioms side_iff
#print axioms probe_S
#print axioms probe_P
#print axioms necessary
end BitConjugacy
