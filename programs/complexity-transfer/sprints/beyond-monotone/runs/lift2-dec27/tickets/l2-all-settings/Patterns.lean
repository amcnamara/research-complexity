import Support
import Many

namespace Settings
open Rewire Rewire.Many

variable {I A B K : Type}

/-- Each use in S is demanded high on rows. Every other use is
    demanded low on columns. No disjointness of the programs is assumed. -/
def RowAt (s : I → Prop) (x : Word I) := ∀ i, s i → x.Row i
def ColAt (s : I → Prop) (y : Word I) := ∀ i, ¬ s i → y.Column i

theorem offSetting (c s : I → Prop) (ne : c ≠ s)
    (X : A → Word I) (Y : B → Word I)
    (row : ∀ a, RowAt s (X a)) (col : ∀ b, ColAt s (Y b))
    (portsX : A → Env) (portsY : B → Env) (body : List Gate) :
    (∀ a r, (X a).result c body r (portsX a) = false) ∨
    (∀ b r, (Y b).result c body r (portsY b) = true) := by
  classical
  by_cases h : ∃ i, s i ∧ ¬ c i
  · obtain ⟨i, hi, lo⟩ := h
    exact .inl fun a => Word.savedLow _ i (row a i hi) c lo body (portsX a)
  have high : ∃ i, ¬ s i ∧ c i := by
    apply Classical.byContradiction
    intro n
    apply ne
    funext i
    exact propext ⟨fun ci => Classical.byContradiction fun si => n ⟨i,si,ci⟩,
      fun si => Classical.byContradiction fun ci => h ⟨i,si,ci⟩⟩
  obtain ⟨i, hi, hh⟩ := high
  exact .inr fun b => Word.savedHigh _ i (col b i hi) c hh body (portsY b)

def drive (gs : List Gate) (addr : I → Nat) (lib : Env) (i : I) : Prop :=
  run gs lib (addr i) = true

def Straddles (s : I → Prop) (addr : I → Nat) (r : Nat) :=
  (∃ i, s i ∧ addr i = r) ∧ (∃ j, ¬ s j ∧ addr j = r)

/-- A network implementing the rewired body on the actual row and column
    products either pays for the list of patterns or the identical program
    still separates a full product after the proposed substitutions. -/
theorem fromRewiring (gs body : List Gate) (read : Nat)
    (rs : List Nat) (addr : I → Nat)
    (patterns : List (I → Prop)) (nd : patterns.Nodup)
    (out : (I → Prop) → Nat) (listed : ∀ s, s ∈ patterns → out s ∈ rs)
    (both : ∀ s, s ∈ patterns → Straddles s addr (out s))
    (X : (I → Prop) → A → Word I) (Y : (I → Prop) → B → Word I)
    (portsX libX afterX : (I → Prop) → A → Env)
    (portsY libY afterY : (I → Prop) → B → Env)
    (row : ∀ s, s ∈ patterns → ∀ a, RowAt s (X s a))
    (col : ∀ s, s ∈ patterns → ∀ b, ColAt s (Y s b))
    (yes : ∀ s, s ∈ patterns → ∀ a,
      (X s a).result (drive gs addr (libX s a)) body read (portsX s a) = true)
    (no : ∀ s, s ∈ patterns → ∀ b,
      (Y s b).result (drive gs addr (libY s b)) body read (portsY s b) = false)
    (label : Nat → (I → Prop))
    (up : ∀ s, s ∈ patterns → ∀ i, label i ≠ s → ∀ a,
      libX s a i = true → afterX s a i = true)
    (down : ∀ s, s ∈ patterns → ∀ i, label i ≠ s → ∀ b,
      afterY s b i = true → libY s b i = true) :
    patterns.length ≤ gs.length + rs.length ∨
    ∃ s, s ∈ patterns ∧
      (∀ a, run gs (afterX s a) (out s) = true) ∧
      (∀ b, run gs (afterY s b) (out s) = false) := by
  apply extractOrPay gs rs label patterns nd out listed libX afterX libY afterY up down
  · intro s hs a
    obtain ⟨i, si, he⟩ := (both s hs).1
    rw [← he]
    exact Word.needsRow _ i (row s hs a i si) _ _ _ _ (yes s hs a)
  · intro s hs b
    obtain ⟨j, sj, he⟩ := (both s hs).2
    rw [← he]
    cases val : run gs (libY s b) (addr j) with
    | false => rfl
    | true => exact False.elim (Word.needsColumn _ j (col s hs b j sj)
        _ _ _ _ (no s hs b) val)

/- Pointwise upper bound at any word for any static grouping of uses.
   The disjunction in helper has only settings that split a group. -/
def Inside (c a : I → Prop) := ∀ i, c i → a i
def Split (g : I → K) (c : I → Prop) := ∃ i j, g i = g j ∧ c i ∧ ¬ c j

def helper (g : I → K) (f : (I → Prop) → Prop) (a : I → Prop) :=
  ∃ c, Split g c ∧ f c ∧ Inside c a

def replacement (g : I → K) (f : (I → Prop) → Prop) (a : I → Prop) (i : I) :=
  helper g f a ∨ ∀ j, g j = g i → a j

theorem common (g : I → K) (f : (I → Prop) → Prop) (a : I → Prop)
    (i j : I) (eq : g i = g j) : replacement g f a i ↔ replacement g f a j := by
  unfold replacement
  rw [eq]

theorem consolidate (g : I → K) (f : (I → Prop) → Prop)
    (mono : ∀ c a, Inside c a → f c → f a) (a : I → Prop) :
    f (replacement g f a) ↔ f a := by
  classical
  constructor
  · intro ok
    by_cases h : helper g f a
    · obtain ⟨c, _, yes, le⟩ := h
      exact mono c a le yes
    · exact mono _ a (fun i r => (r.resolve_left h) i rfl) ok
  · intro yes
    apply mono a _ _ yes
    intro i ai
    by_cases h : Split g a
    · exact .inl ⟨a,h,yes,fun _ q => q⟩
    · right
      intro j he
      exact Classical.byContradiction fun nj => h ⟨i,j,he.symm,ai,nj⟩

#print axioms offSetting
#print axioms fromRewiring
#print axioms common
#print axioms consolidate
end Settings
