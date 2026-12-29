import Std

/- Prefixes are stored in reverse order. New address bits are consed at
   the front, while signals continue to inspect printed bits left to right. -/
namespace PrefixCost

abbrev Word := List Bool
abbrev Row := Nat → Bool
abbrev Wire := Row → Bool
abbrev Bank := Wire → Prop

def bit (i : Nat) : Wire := fun x => x i
def signal : Word → Wire
  | [] => fun _ => true
  | a :: p => fun x => signal p x && (if a then bit p.length x else !(bit p.length x))

def matchesRow : Word → Row → Prop
  | [] => fun _ => True
  | a :: p => fun x => matchesRow p x ∧ x p.length = a

theorem sound (p : Word) (x : Row) : signal p x = true ↔ matchesRow p x := by
  induction p with
  | nil => simp [signal, matchesRow]
  | cons a p ih => cases a <;> simp [signal, matchesRow, bit, ih]

def includeWire (W : Bank) (u : Wire) : Bank := fun v => v = u ∨ W v
def has (U V : Bank) := ∀ w, U w → V w

/-- Each rule adds one physical gate and preserves all existing wires.
    The original answer A has already been paid for in the input DAG. -/
inductive Built (N : Nat) (A : Wire) : Nat → Bank → Prop
  | inputs : Built N A 0 (fun w => w = A ∨ w = signal [] ∨ ∃ i, i < N ∧ w = bit i)
  | neg {n W u} (h : Built N A n W) (hu : W u) :
      Built N A (n+1) (includeWire W (fun x => !(u x)))
  | conj {n W u v} (h : Built N A n W) (hu : W u) (hv : W v) :
      Built N A (n+1) (includeWire W (fun x => u x && v x))
  | disj {n W u v} (h : Built N A n W) (hu : W u) (hv : W v) :
      Built N A (n+1) (includeWire W (fun x => u x || v x))

variable {N n b : Nat} {A : Wire} {W : Bank}

theorem inputBit (h : Built N A n W) (i : Nat) (hi : i < N) : W (bit i) := by
  induction h with
  | inputs => exact .inr (.inr ⟨i, hi, rfl⟩)
  | neg _ _ ih | conj _ _ _ ih | disj _ _ _ ih => exact Or.inr ih

theorem extend (h : Built N A n W) (p a : Word) (hp : W (signal p))
    (hl : (a ++ p).length ≤ N) :
    ∃ m V, Built N A m V ∧ m ≤ n + 2*a.length ∧ has W V ∧ V (signal (a ++ p)) := by
  induction a with
  | nil => exact ⟨n, W, h, by simp, fun _ w => w, hp⟩
  | cons c a ih =>
    have le : (a ++ p).length < N := by simpa using hl
    obtain ⟨m, V, bv, hm, sub, hv⟩ := ih (Nat.le_of_lt le)
    have raw := inputBit bv _ le
    cases c
    · refine ⟨m+1+1, _, (bv.neg raw).conj (Or.inr hv) (Or.inl rfl), ?_, ?_, Or.inl rfl⟩
      · simp only [List.length_cons]; omega
      · exact fun w hw => Or.inr (Or.inr (sub w hw))
    · refine ⟨m+1, _, bv.conj hv raw, ?_, ?_, Or.inl rfl⟩
      · simp only [List.length_cons]; omega
      · exact fun w hw => Or.inr (sub w hw)

-- Emitted words are newest first. Roots can be represented by an empty digit.
inductive History (N b : Nat) : List Word → Prop
  | nil : History N b []
  | emit {ps p a} (h : History N b ps) (parent : p = [] ∨ p ∈ ps)
      (digit : a.length ≤ b) (len : (a ++ p).length ≤ N) :
      History N b ((a ++ p) :: ps)

theorem compile {ps : List Word} (h : History N b ps) (answer : Wire) :
    ∃ m V, Built N answer m V ∧ m ≤ 2*b*ps.length ∧ V answer ∧ V (signal []) ∧
      ∀ p ∈ ps, V (signal p) := by
  induction h with
  | nil => exact ⟨0, _, .inputs, Nat.zero_le _, Or.inl rfl, Or.inr (Or.inl rfl), by simp⟩
  | @emit ps p a h parent digit len ih =>
    obtain ⟨m, V, bv, hm, ha, he, all⟩ := ih
    have hp : V (signal p) := parent.elim (fun h => h.symm ▸ he) (all p)
    obtain ⟨k, U, bu, hk, sub, hu⟩ := extend bv p a hp len
    refine ⟨k, U, bu, ?_, sub _ ha, sub _ he, ?_⟩
    · rw [List.length_cons, Nat.mul_succ]
      omega
    · intro q hq
      rcases List.mem_cons.mp hq with hq | hq
      · exact hq.symm ▸ hu
      · exact sub _ (all q hq)

def overwrite : List (Word × Bool) → Wire → Wire
  | [], a => a
  | (p, true) :: tail, a => fun x => overwrite tail a x || signal p x
  | (p, false) :: tail, a => fun x => overwrite tail a x && !(signal p x)

theorem correct (h : Built N A n W) (ha : W A) (fixes : List (Word × Bool))
    (ready : ∀ u ∈ fixes, W (signal u.1)) :
    ∃ m V, Built N A m V ∧ m ≤ n + 2*fixes.length ∧ has W V ∧ V (overwrite fixes A) := by
  induction fixes with
  | nil => exact ⟨n, W, h, by simp, fun _ w => w, ha⟩
  | cons u tail ih =>
    obtain ⟨m, V, bv, hm, sub, hv⟩ := ih fun x hx => ready x (List.mem_cons_of_mem _ hx)
    have hp := sub _ (ready u (by simp))
    rcases u with ⟨p, _ | _⟩
    · refine ⟨m+1+1, _, (bv.neg hp).conj (Or.inr hv) (Or.inl rfl), ?_, ?_, Or.inl rfl⟩
      · simp only [List.length_cons]; omega
      · exact fun w hw => Or.inr (Or.inr (sub w hw))
    · refine ⟨m+1, _, bv.disj hv hp, ?_, ?_, Or.inl rfl⟩
      · simp only [List.length_cons]; omega
      · exact fun w hw => Or.inr (sub w hw)

#print axioms sound
#print axioms compile
#print axioms correct
end PrefixCost
