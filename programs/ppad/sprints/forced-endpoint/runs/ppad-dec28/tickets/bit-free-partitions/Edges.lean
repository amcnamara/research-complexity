import Std

/- Complete mutual graph of the three-colour-entry template.
   Tag values are the two-bit words 00, 01, 10, 11 in this order. -/
namespace PrintedFace

inductive Tag | start | middle | final | unused
  deriving DecidableEq
open Tag

structure V (D E : Type) where
  colour : Bool
  tag : Tag
  data : D → Bool
  check : E → Bool
  feedback : E → Bool

variable {D E : Type}
def blank {I : Type} : I → Bool := fun _ => false
def pulse (u h : E → Bool) : E → Bool := fun i => u i && !h i

theorem pulse_eq (u h : E → Bool) :
    pulse u h = h ↔ u = blank ∧ h = blank := by
  constructor
  · intro eq
    have both (i : E) : u i = false ∧ h i = false := by
      have v : (u i && !h i) = h i := congrFun eq i
      cases hu : u i <;> cases hh : h i <;> simp_all
    exact ⟨funext (fun i => (both i).1), funext (fun i => (both i).2)⟩
  · rintro ⟨rfl, rfl⟩
    rfl

def source : V D E := ⟨false, start, blank, blank, blank⟩
def mid (a : Bool) : V D E := ⟨a, middle, blank, blank, blank⟩
def tip (x : D → Bool) (b : Bool) : V D E := ⟨b, final, x, blank, blank⟩

variable (x : D → Bool) (G : (D → Bool) → E → Bool) (a b c : Bool)

def succ (v : V D E) : V D E :=
  ⟨match v.tag with | start => a | middle => b | _ => false,
   match v.tag with | start => middle | middle => final | _ => start,
   match v.tag with | middle => x | _ => blank,
   blank, pulse v.check v.feedback⟩

def pred (w : V D E) : V D E :=
  ⟨match w.tag with | final => c | _ => false,
   match w.tag with | final => middle | _ => start,
   blank, G w.data, w.feedback⟩

theorem valid (h : G blank = blank) :
    pred G c source = source ∧ succ (E := E) x a b source ≠ source ∧
    pred G c (succ x a b source) = source := by
  have z : pulse (E := E) blank blank = blank := rfl
  simp [source, pred, succ, h, z]

theorem tails (h : G blank = blank) (v : V D E) :
    pred G c (succ x a b v) = v ↔
      v = source ∨ (v = mid c ∧ G x = blank) := by
  obtain ⟨d,t,u,z,r⟩ := v
  cases t <;> simp [succ, pred, source, mid, h, pulse_eq]

  · intro _
    constructor
    · rintro ⟨hu, _, hz, hr⟩
      exact ⟨hu.symm, hz, hr⟩
    · rintro ⟨hu, hz, hr⟩
      exact ⟨hu.symm, hz.symm, hz, hr⟩
  · constructor
    · rintro ⟨hd, hu, hg, hz, hr⟩
      exact ⟨⟨hd.symm, hu.symm, hz, hr⟩, hg.trans hz⟩
    · rintro ⟨⟨hd, hu, hz, hr⟩, hg⟩
      exact ⟨hd.symm, hu.symm, hg.trans hz.symm, hz, hr⟩

def edge (v w : V D E) : Prop :=
  succ x a b v = w ∧ pred G c w = v

theorem edges (h : G blank = blank) (v w : V D E) :
    edge x G a b c v w ↔
      (v = source ∧ w = mid a) ∨ (G x = blank ∧ v = mid c ∧ w = tip x b) := by
  have e : edge x G a b c v w ↔
      pred G c (succ x a b v) = v ∧ succ x a b v = w := by
    unfold edge
    constructor
    · rintro ⟨rfl, hw⟩
      exact ⟨hw, rfl⟩
    · rintro ⟨hv, rfl⟩
      exact ⟨rfl, hv⟩
  rw [e, tails x G a b c h]
  have startStep : succ (E := E) x a b source = mid a := rfl
  have endStep : succ (E := E) x a b (mid c) = tip x b := rfl
  constructor
  · rintro ⟨rfl | ⟨rfl, hg⟩, rfl⟩
    · exact .inl ⟨rfl, startStep⟩
    · exact .inr ⟨hg, rfl, endStep⟩
  · rintro (⟨rfl, rfl⟩ | ⟨hg, rfl, rfl⟩)
    · exact ⟨.inl rfl, startStep⟩
    · exact ⟨.inr ⟨rfl, hg⟩, endStep⟩


def answer (v : V D E) : Prop :=
  v ≠ source ∧ ((∃ w, edge x G a b c v w) ↔ ¬ ∃ w, edge x G a b c w v)

open scoped Classical in
theorem answers (h : G blank = blank) (v : V D E) :
    answer x G a b c v ↔
      if G x = blank then
        v = tip x b ∨ (a ≠ c ∧ (v = mid a ∨ v = mid c))
      else v = mid a := by
  classical
  have out : (∃ w, edge x G a b c v w) ↔
      v = source ∨ (v = mid c ∧ G x = blank) := by
    rw [← tails x G a b c h]
    constructor
    · rintro ⟨w, rfl, hw⟩
      exact hw
    · exact fun hv => ⟨_, rfl, hv⟩
  have inc : (∃ w, edge x G a b c w v) ↔
      v = mid a ∨ (G x = blank ∧ v = tip x b) := by
    simp only [edges x G a b c h]
    constructor
    · rintro ⟨w, ⟨_, hm⟩ | ⟨hg, _, ht⟩⟩
      · exact .inl hm
      · exact .inr ⟨hg, ht⟩
    · rintro (hm | ⟨hg, ht⟩)
      · exact ⟨source, .inl ⟨rfl, hm⟩⟩
      · exact ⟨mid c, .inr ⟨hg, rfl, ht⟩⟩
  rw [answer, out, inc]
  split <;> rename_i hg
  · by_cases ht : v = tip x b
    · subst v
      simp [tip, mid, source, hg]
    by_cases hm : v = mid a
    · subst v
      simp [tip, mid, source, hg]
    by_cases hc : v = mid c
    · subst v
      have ne : a ≠ c := fun e => hm (congrArg mid e.symm)
      simp [tip, mid, source, hg, ne, Ne.symm ne]
    simp [ht, hm, hc, hg]
  · by_cases hm : v = mid a
    · subst v
      simp [mid, source, hg]
    simp [hg, hm]

end PrintedFace
#print axioms PrintedFace.valid
#print axioms PrintedFace.edges
#print axioms PrintedFace.answers
