import Mathlib.Data.Set.Basic
import Mathlib.Order.Monotone.Basic
import Mathlib.Data.List.Basic

/-!
One fixed input. Histories list actions in reverse order. A bucket holds a set
of true wires (occupancy plus possible values of individual state bits).
The update interface asks for monotonicity on arbitrary, even inconsistent
wire sets, and exact behavior only on empty buckets and singleton encodings.
-/

namespace TotalDeletions

structure Process (Action State Wire : Type) where
  start : State
  enabled : ℕ → State → Action → Prop
  step : ℕ → State → Action → State
  accepts : State → Prop
  code : State → Set Wire
  send : ℕ → Action → Set Wire → Set Wire
  keep : ∀ i a, Monotone (send i a)
  silent : ∀ i a, send i a ∅ = ∅
  correct : ∀ i a s w, w ∈ send i a (code s) ↔
    enabled i s a ∧ w ∈ code (step i s a)
  test : Set Wire → Prop
  test_mono : Monotone test
  test_empty : ¬ test ∅
  test_code : ∀ s, test (code s) ↔ accepts s

structure Wiring (Action Bucket : Type) where
  first : Bucket
  target : ℕ → Action → Bucket → Bucket

variable {A S I B : Type}

def Wiring.bucket (h : Wiring A B) : List A → B
  | [] => h.first
  | a :: p => h.target p.length a (h.bucket p)

namespace Process

variable (P : Process A S I) (h : Wiring A B)

def state : List A → S
  | [] => P.start
  | a :: p => P.step p.length (state p) a

def live : List A → Prop
  | [] => True
  | a :: p => live p ∧ P.enabled p.length (P.state p) a

def atBucket (n : ℕ) (b : B) (p : List A) : Prop :=
  p.length = n ∧ P.live p ∧ h.bucket p = b

def separates (n : ℕ) : Prop :=
  ∀ i ≤ n, ∀ b p q, P.atBucket h i b p → P.atBucket h i b q → p = q

/-- The implemented union of incoming wire sets. No quantifier over histories. -/
def merged : ℕ → B → Set I
  | 0, b => {w | h.first = b ∧ w ∈ P.code P.start}
  | n + 1, b => {w | ∃ u a, h.target n a u = b ∧ w ∈ P.send n a (merged n u)}

/-- Even when live histories collide, their individual true rails survive. -/
theorem preserves (p : List A) (hp : P.live p) :
    P.code (P.state p) ⊆ P.merged h p.length (h.bucket p) := by
  induction p with
  | nil =>
    intro w hw
    exact ⟨rfl, hw⟩
  | cons a p ih =>
    rw [live] at hp
    intro w hw
    refine ⟨h.bucket p, a, rfl, P.keep _ _ (ih hp.1) ?_⟩
    exact (P.correct _ _ _ _).mpr ⟨hp.2, hw⟩

theorem located {n : ℕ} {b : B} {p : List A} (hp : P.atBucket h n b p) :
    P.code (P.state p) ⊆ P.merged h n b := by
  obtain ⟨rfl, hl, rfl⟩ := hp
  exact P.preserves h p hl

/-- If a bucket has no true path, exactness means it must send nothing.
Otherwise its stored wires coincide with the one real path there. -/
theorem bucket_cases {n : ℕ} (sep : P.separates h n)
    (explained : ∀ b w, w ∈ P.merged h n b →
      ∃ p, P.atBucket h n b p ∧ w ∈ P.code (P.state p)) (b : B) :
    P.merged h n b = ∅ ∨
      ∃ p, P.atBucket h n b p ∧ P.merged h n b = P.code (P.state p) := by
  by_cases here : ∃ p, P.atBucket h n b p
  · obtain ⟨p, hp⟩ := here
    refine Or.inr ⟨p, hp, Set.Subset.antisymm ?_ (P.located h hp)⟩
    intro w hw
    obtain ⟨q, hq, hwq⟩ := explained b w hw
    rw [sep n le_rfl b p q hp hq]
    exact hwq
  · left
    apply Set.Subset.antisymm _ (Set.empty_subset _)
    intro w hw
    obtain ⟨p, hp, _⟩ := explained b w hw
    exact here ⟨p, hp⟩

/-- No spurious rail in a copy that separates all true prefixes. -/
theorem explained {n : ℕ} (sep : P.separates h n) :
    ∀ b w, w ∈ P.merged h n b →
      ∃ p, P.atBucket h n b p ∧ w ∈ P.code (P.state p) := by
  induction n with
  | zero =>
    intro b w hw
    exact ⟨[], ⟨rfl, trivial, hw.1⟩, hw.2⟩
  | succ n ih =>
    have prev : P.separates h n :=
      fun i hi => sep i (Nat.le_trans hi (Nat.le_succ n))
    intro b w hw
    obtain ⟨u, a, edge, wire⟩ := hw
    rcases P.bucket_cases h prev (ih prev) u with empty | ⟨p, ⟨len, hl, hb⟩, exactCode⟩
    · rw [empty, P.silent] at wire
      contradiction
    · rw [exactCode, P.correct] at wire
      refine ⟨a :: p, ⟨by simp [len], ?_, ?_⟩, ?_⟩
      · rw [live, len]
        exact ⟨hl, wire.1⟩
      · rw [Wiring.bucket, len, hb]
        exact edge
      · rw [state, len]
        exact wire.2

def output (n : ℕ) : Prop := ∃ b, P.test (P.merged h n b)

def success (n : ℕ) : Prop := ∃ p : List A, p.length = n ∧ P.live p ∧ P.accepts (P.state p)

theorem no_loss {n : ℕ} (ok : P.success n) : P.output h n := by
  obtain ⟨p, rfl, hl, ha⟩ := ok
  exact ⟨h.bucket p, P.test_mono (P.preserves h p hl) ((P.test_code _).mpr ha)⟩

theorem no_gain {n : ℕ} (sep : P.separates h n) (ok : P.output h n) : P.success n := by
  obtain ⟨b, hb⟩ := ok
  rcases P.bucket_cases h sep (P.explained h sep) b with empty | ⟨p, ⟨len, hl, _⟩, exactCode⟩
  · rw [empty] at hb
    exact False.elim (P.test_empty hb)
  · rw [exactCode, P.test_code] at hb
    exact ⟨p, len, hl, hb⟩

/-- The separating copy can depend on the fixed input. -/
theorem and_copies (family : Set (Wiring A B)) (n : ℕ)
    (some_good : ∃ f ∈ family, P.separates f n) :
    (∀ f ∈ family, P.output f n) ↔ P.success n := by
  obtain ⟨f, hf, good⟩ := some_good
  exact ⟨fun ok => P.no_gain f good (ok f hf), fun ok g _ => P.no_loss g ok⟩

#print axioms TotalDeletions.Process.preserves
#print axioms TotalDeletions.Process.explained
#print axioms TotalDeletions.Process.and_copies

end Process
end TotalDeletions
