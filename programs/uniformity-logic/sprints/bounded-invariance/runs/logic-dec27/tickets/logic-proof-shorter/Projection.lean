import Std

namespace Shorter
section Letters

variable {V I A : Type} (letter : V → I → A)

def agrees (w : I → A) (i j : I) (x : V) :=
  letter x i = w i ∧ letter x j = w j

def twice (w : I → A) :=
  ∀ i j, ∃ x y, x ≠ y ∧ agrees letter w i j x ∧ agrees letter w i j y

def onceOrMore (w : I → A) :=
  ∀ i j, ∃ x, agrees letter w i j x

theorem twice.enough {w : I → A} (h : twice letter w) : onceOrMore letter w := by
  intro i j
  obtain ⟨x, _, _, a, _⟩ := h i j
  exact ⟨x, a⟩

-- A distinct old pair can depend on i,j. No global old realization of
-- either vector is required. The same Boolean works at every coordinate.
theorem compatible (edge : V → V → Bool) (allowed : I → A → A → Bool → Prop)
    (legal : ∀ x y, x ≠ y → ∀ i, allowed i (letter x i) (letter y i) (edge x y))
    {w v : I → A} (many : twice letter w) (somewhere : onceOrMore letter v) :
    ∃ b, ∀ i, allowed i (w i) (v i) b := by
  classical
  have paired : ∀ i j, ∃ b, allowed i (w i) (v i) b ∧ allowed j (w j) (v j) b := by
    intro i j
    obtain ⟨y, yi, yj⟩ := somewhere i j
    obtain ⟨p, q, ne, hp, hq⟩ := many i j
    obtain ⟨x, hxy, xi, xj⟩ : ∃ x, x ≠ y ∧ agrees letter w i j x := by
      by_cases h : p = y
      · exact ⟨q, h ▸ Ne.symm ne, hq⟩
      · exact ⟨p, h, hp⟩
    refine ⟨edge x y, ?_, ?_⟩
    · rw [← xi, ← yi]
      exact legal x y hxy i
    · rw [← xj, ← yj]
      exact legal x y hxy j
  by_cases ok : ∀ i, allowed i (w i) (v i) false
  · exact ⟨false, ok⟩
  obtain ⟨i, hi⟩ := Classical.not_forall.mp ok
  refine ⟨true, fun j => ?_⟩
  obtain ⟨b, bi, bj⟩ := paired i j
  cases b with
  | false => exact (hi bi).elim
  | true => exact bj

end Letters

section Rows

variable {O : Type}

-- Each column offers the sets of obligations covered by its allowed bits.
-- The calculation lists union masks. Equal masks can be identified.
abbrev Mask (O : Type) := O → Prop

def reachable : List (List (Mask O)) → List (Mask O)
  | [] => [fun _ => False]
  | bits :: rest =>
      (reachable rest).flatMap fun old => bits.map fun b o => old o ∨ b o

-- The independent specification passes on just the obligations left unpaid.
def pay : List (List (Mask O)) → Mask O → Prop
  | [], need => ∀ o, ¬need o
  | bits :: rest, need =>
      ∃ b ∈ bits, pay rest (fun o => need o ∧ ¬b o)

theorem row (columns : List (List (Mask O))) (need : Mask O) :
    pay columns need ↔ ∃ m ∈ reachable columns, ∀ o, need o → m o := by
  classical
  induction columns generalizing need with
  | nil => simp [pay, reachable]
  | cons bits rest ih =>
    rw [pay, reachable]
    constructor
    · rintro ⟨b, hb, later⟩
      obtain ⟨old, inside, covered⟩ := (ih _).mp later
      refine ⟨fun o => old o ∨ b o,
        List.mem_flatMap.mpr ⟨old, inside, List.mem_map.mpr ⟨b, hb, rfl⟩⟩, ?_⟩
      intro o request
      by_cases ok : b o
      · exact Or.inr ok
      · exact Or.inl (covered o ⟨request, ok⟩)
    · rintro ⟨m, mem, cover⟩
      obtain ⟨old, inside, made⟩ := List.mem_flatMap.mp mem
      obtain ⟨b, hb, rfl⟩ := List.mem_map.mp made
      exact ⟨b, hb, (ih _).mpr ⟨old, inside,
        fun o h => (cover o h.1).resolve_right h.2⟩⟩

end Rows
section Support

variable {W R O : Type}
variable (legal : W → R → Prop) (need : W → O → Prop)
  (rowGives : W → R → O → Prop) (otherGives : W → O → W → Prop)

-- need excludes diagonal coverage. otherGives already includes legality
-- and existence of an edge bit. R is the type of entire incidence rows.
def feasible (S : W → Prop) (w : W) (r : R) :=
  legal w r ∧ ∀ o, need w o → rowGives w r o ∨ ∃ v, S v ∧ otherGives w o v

def prune (S : W → Prop) (w : W) :=
  S w ∧ ∃ r, feasible legal need rowGives otherGives S w r

def round (initial : W → Prop) : Nat → W → Prop
  | 0 => initial
  | n+1 => prune legal need rowGives otherGives (round initial n)

-- Stronger than preservation of words alone. Every actual feasible row
-- survives, including any particular row needed by an exceptional point.
theorem preserved (initial actual : W → Prop)
    (inc : ∀ w, actual w → initial w)
    (supply : ∀ w, actual w → ∃ r, feasible legal need rowGives otherGives actual w r)
    (n : Nat) :
    let S := round legal need rowGives otherGives initial n
    (∀ w, actual w → S w) ∧
    ∀ w r, feasible legal need rowGives otherGives actual w r →
      feasible legal need rowGives otherGives S w r := by
  have keep : ∀ m w, actual w → round legal need rowGives otherGives initial m w := by
    intro m
    induction m with
    | zero => exact inc
    | succ m ih =>
      intro w hw
      obtain ⟨r, valid, cover⟩ := supply w hw
      refine ⟨ih w hw, r, valid, ?_⟩
      intro o ho
      rcases cover o ho with paid | ⟨v, hv, pair⟩
      · exact Or.inl paid
      · exact Or.inr ⟨v, ih v hv, pair⟩
  refine ⟨keep n, ?_⟩
  rintro w r ⟨valid, cover⟩
  refine ⟨valid, ?_⟩
  intro o ho
  rcases cover o ho with paid | ⟨v, hv, pair⟩
  · exact Or.inl paid
  · exact Or.inr ⟨v, keep n v hv, pair⟩

end Support
#print axioms preserved
#print axioms compatible
#print axioms row
end Shorter
