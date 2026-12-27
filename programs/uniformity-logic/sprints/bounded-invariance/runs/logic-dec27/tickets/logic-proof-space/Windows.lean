import Std

/-!
Events are recorded newest first. Each buffer is exactly w bits, indexed by
distance behind the running maximum. For the input use bit positions, for
the printed formula use variable numbers. Marker symbols need no choices.
-/
namespace ProofWindows

abbrev Event := Nat × Bool
abbrev Buffer (w : Nat) := Fin w → Bool
abbrev Word := Nat → Bool

def top : List Event → Nat
  | [] => 0
  | e :: es => max e.1 (top es)

def Legal (w : Nat) : List Event → Prop
  | [] => True
  | (j, _) :: es => Legal w es ∧ top es < j + w ∧ 0 < w

def OneWord (es : List Event) : Prop :=
  ∃ a : Word, ∀ e ∈ es, a e.1 = e.2

def Keep {w : Nat} (old new : Nat) (f g : Buffer w) : Prop :=
  ∀ (i k : Fin w), i.val ≤ old → k.val ≤ new →
    old - i.val = new - k.val → f i = g k

def Run (w : Nat) : List Event → Buffer w → Prop
  | [], _ => True
  | (j,b) :: es, g =>
    ∃ f, Run w es f ∧ Keep (top es) (max j (top es)) f g ∧
      ∃ k : Fin w, j + k.val = max j (top es) ∧ g k = b

def View {w : Nat} (h : Nat) (f : Buffer w) (a : Word) : Prop :=
  ∀ i : Fin w, i.val ≤ h → f i = a (h - i.val)

theorem sound {es : List Event} {w : Nat} {g : Buffer w} (run : Run w es g) :
    Legal w es ∧ ∃ a : Word, View (top es) g a ∧
      ∀ e ∈ es, a e.1 = e.2 ∧ e.1 ≤ top es := by
  induction es generalizing g with
  | nil =>
    refine ⟨trivial, fun _ => if h : 0 < w then g ⟨0, h⟩ else false, ?_, by simp⟩
    intro i hi
    change i.val ≤ 0 at hi
    have pos : 0 < w := by omega
    have eq : i = ⟨0, pos⟩ := Fin.ext (Nat.eq_zero_of_le_zero hi)
    rw [eq, dif_pos pos]
  | cons e es ih =>
    obtain ⟨j, b⟩ := e
    simp only [Run] at run
    obtain ⟨f, old, same, k, addr, seen⟩ := run
    obtain ⟨safe, a, view, data⟩ := ih old
    let h := max j (top es)
    let a' : Word := fun r =>
      if r ≤ top es then a r
      else if i : h - r < w then g ⟨h - r, i⟩ else false
    have next : View h g a' := by
      intro i hi
      by_cases l : h - i.val ≤ top es
      · let p : Fin w := ⟨top es - (h - i.val), by
          have : top es ≤ h := Nat.le_max_right _ _
          omega⟩
        have hp : p.val ≤ top es := Nat.sub_le _ _
        have eq : top es - p.val = h - i.val := by unfold p; simp; omega
        rw [← same p i hp hi eq, view p hp, eq]
        simp [a', l]
      · have eq : h - (h - i.val) = i.val := by omega
        simp [a', l, eq]
    have ha : j + k.val = h := addr
    have hv := next k (by omega)
    have id : h - k.val = j := by omega
    rw [id, seen] at hv
    refine ⟨?_, a', next, ?_⟩
    · simp only [Legal]
      exact ⟨safe, by omega, by omega⟩
    · intro e he
      simp only [List.mem_cons] at he
      change a' e.1 = e.2 ∧ e.1 ≤ h
      rcases he with rfl | he
      · exact ⟨hv.symm, Nat.le_max_left _ _⟩
      · obtain ⟨bit, le⟩ := data e he
        exact ⟨by simp [a', le, bit], Nat.le_trans le (Nat.le_max_right _ _)⟩

def snap (w : Nat) (h : Nat) (a : Word) : Buffer w := fun i => a (h - i.val)

theorem complete {es : List Event} {w : Nat} {a : Word} (safe : Legal w es)
    (data : ∀ e ∈ es, a e.1 = e.2) : Run w es (snap w (top es) a) := by
  induction es with
  | nil => trivial
  | cons e es ih =>
    obtain ⟨j,b⟩ := e
    simp only [Legal] at safe
    obtain ⟨old, reach, pos⟩ := safe
    simp only [Run, top]
    refine ⟨_, ih old (fun e he => data e (List.mem_cons_of_mem _ he)), ?_, ?_⟩
    · intro i k _ _ eq
      exact congrArg a eq
    · let k : Fin w := ⟨max j (top es) - j, by omega⟩
      refine ⟨k, by simp [k]; omega, ?_⟩
      have eq : max j (top es) - k.val = j := by simp [k]; omega
      rw [snap, eq]
      exact data (j,b) (by simp)

theorem local_iff {es : List Event} {w : Nat} :
    (∃ g, Run w es g) ↔ Legal w es ∧ OneWord es := by
  constructor
  · rintro ⟨g, run⟩
    obtain ⟨safe, a, _, data⟩ := sound run
    exact ⟨safe, a, fun e he => (data e he).1⟩
  · rintro ⟨safe, a, data⟩
    exact ⟨_, complete safe data⟩

#print axioms local_iff
end ProofWindows
