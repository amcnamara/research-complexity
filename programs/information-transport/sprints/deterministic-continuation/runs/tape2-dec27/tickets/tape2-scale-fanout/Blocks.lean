import Cover

/-! Disjoint blocks of eligible pins. On each tested row only proofs of the
    bit opposite to baseline need to be separated on the chosen blocks. -/

namespace TerminalCover.Blocks

variable {I K J : Type} {x : I → Bool} {m k : K → Bool}
         {u : K → Option J} {s : J → Bool} {t : Expr I K}
         {b : Bool} {L : List I} {V : List (K × Expr I K)}

/-- None fixes a pin at its baseline decision, some j toggles it with j. -/
def mix (m : K → Bool) (u : K → Option J) (s : J → Bool) (e : K) :=
  match u e with
  | none => m e
  | some j => if s j then !(m e) else m e

def free (m : K → Bool) (u : K → Option J) (e : K) (a : Bool) : Prop :=
  u e = none → m e = a

def touches (u : K → Option J) (V : List (K × Expr I K)) (j : J) :=
  ∃ e g, (e,g) ∈ V ∧ u e = some j

def Separate (m k : K → Bool) (u : K → Option J) (s : J → Bool)
    (t : Expr I K) (x : I → Bool) (b : Bool) :=
  ∀ L V, Proof x k (free m u) t b L V →
    ∀ i j, s i = true → s j = true → touches u V i → touches u V j → i = j

theorem loosenBlocks (p : Proof x k (exactPins (mix m u s)) t b L V) :
    Proof x k (free m u) t b L V := by
  have ok {e : K} {a : Bool} (h : exactPins (mix m u s) e a) : free m u e a := by
    intro untagged
    simpa [exactPins,mix,untagged] using h
  induction p with
  | leaf i => exact .leaf i
  | neg _ ih => exact .neg ih
  | left _ ih => exact .left ih
  | right _ ih => exact .right ih
  | both _ _ ih jh => exact .both ih jh
  | stop e h => exact .stop e (ok h)
  | keep e h _ ih => exact .keep e (ok h) ih

theorem hasVisit (baseline : val x m k t ≠ b)
    (p : Proof x k (exactPins (mix m u s)) t b L V) :
    ∃ i, s i = true ∧ touches u V i := by
  apply Classical.byContradiction
  intro noneChosen
  apply baseline
  apply replay p x m (fun _ _ => rfl)
  intro e g mem
  left
  cases hu : u e with
  | none => simp [mix,hu]
  | some i =>
    have off : s i ≠ true := fun on => noneChosen ⟨i,on,e,g,mem,hu⟩
    simp [mix,hu,off]

variable [DecidableEq J]

def single (i j : J) := decide (j = i)

theorem agrees (sep : Separate m k u s t x b)
    (p : Proof x k (free m u) t b L V) {i : J}
    (onI : s i = true) (hit : touches u V i)
    {e g} (mem : (e,g) ∈ V) :
    mix m u s e = mix m u (single i) e := by
  cases hu : u e with
  | none => simp [mix,hu]
  | some j =>
    by_cases eq : j = i
    · subst j
      simp [mix,hu,single,onI]
    have off : s j ≠ true := fun on =>
      eq (sep L V p j i on onI ⟨e,g,mem,hu⟩ hit)
    simp [mix,hu,single,eq,off]

theorem union (baseline : val x m k t ≠ b) (sep : Separate m k u s t x b) :
    val x (mix m u s) k t = b ↔
      ∃ i, s i = true ∧ val x (mix m u (single i)) k t = b := by
  constructor
  · intro change
    obtain ⟨ls,vs,p⟩ := witness t x (mix m u s) k
    rw [change] at p
    obtain ⟨i,onI,hit⟩ := hasVisit baseline p
    refine ⟨i,onI,?_⟩
    apply replay p x _ (fun _ _ => rfl)
    exact fun _ _ mem => .inl (agrees sep (loosenBlocks p) onI hit mem)
  · rintro ⟨i,onI,change⟩
    obtain ⟨ls,vs,p⟩ := witness t x (mix m u (single i)) k
    rw [change] at p
    obtain ⟨j,onJ,hit⟩ := hasVisit baseline p
    have eq : j = i := by simpa [single] using onJ
    subst j
    apply replay p x _ (fun _ _ => rfl)
    exact fun _ _ mem => .inl (agrees sep (loosenBlocks p) onI hit mem).symm

theorem supported {H : I → Prop} (ordinary : Supported H k m t)
    (each : ∀ i, s i = true → Supported H k (mix m u (single i)) t)
    (sep : ∀ x, ¬ Slice H x → Separate m k u s t x true) :
    Supported H k (mix m u s) t := by
  intro x yes
  apply Classical.byContradiction
  intro outside
  have baseline : val x m k t ≠ true := fun h => outside (ordinary x h)
  obtain ⟨i,onI,p⟩ := (union baseline (sep x outside)).mp yes
  exact outside (each i onI x p)

theorem marker (baseline : val x m k t ≠ b) (sep : Separate m k u s t x b)
    (i : J) (unique : ∀ j, val x (mix m u (single j)) k t = b ↔ j = i) :
    val x (mix m u s) k t = b ↔ s i = true := by
  rw [union baseline sep]
  constructor
  · rintro ⟨j,onJ,h⟩
    rw [← (unique j).mp h]
    exact onJ
  · exact fun h => ⟨i,h,(unique i).mpr rfl⟩

#print axioms TerminalCover.Blocks.hasVisit
#print axioms TerminalCover.Blocks.agrees
#print axioms TerminalCover.Blocks.union
#print axioms TerminalCover.Blocks.supported
#print axioms TerminalCover.Blocks.marker
end TerminalCover.Blocks
