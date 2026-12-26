import Std

/-!
Columnwise evaluation of a positive Boolean query. The data and address are
fixed, so raw input wires appear as constants. Positive is a closure property
of functions on the answer wires. It carries no formula-size assumption.
-/
namespace SharedQuery

variable {I J : Type}
abbrev Word (J : Type) := J → Bool

def Sub (u v : Word J) : Prop := ∀ j, u j = true → v j = true
def Inc (h : Word J → Bool) : Prop :=
  ∀ u v, Sub u v → h u = true → h v = true

inductive Positive : (Word I → Bool) → Prop
  | const (b : Bool) : Positive (fun _ => b)
  | wire (i : I) : Positive (fun v => v i)
  | meet {f g} : Positive f → Positive g → Positive (fun v => f v && g v)
  | join {f g} : Positive f → Positive g → Positive (fun v => f v || g v)

def Commutes (h : Word J → Bool) (y : I → Word J) (q : Word I → Bool) : Prop :=
  h (fun j => q (fun i => y i j)) = q (fun i => h (y i))

private theorem meet_eq {u v : Word J} (a : Sub u v) :
    (fun j => u j && v j) = u := by
  funext j
  cases hu : u j with
  | false => rfl
  | true => simp [a j hu]

private theorem join_eq {u v : Word J} (a : Sub u v) :
    (fun j => u j || v j) = v := by
  funext j
  cases hu : u j with
  | false => rfl
  | true => simp [a j hu]

private theorem absorb {u v : Bool} (a : u = true → v = true) :
    u = (u && v) ∧ v = (u || v) := by
  cases u <;> cases v <;> simp_all

def Row (y : I → Word J) (u : Word J) : Prop :=
  (∃ b, u = fun _ => b) ∨ ∃ i, u = y i

theorem commute (h : Word J → Bool) (y : I → Word J)
    (ends : ∀ b, h (fun _ => b) = b)
    (chain : ∀ i k, Sub (y i) (y k) ∨ Sub (y k) (y i))
    (ordered : ∀ i k, Sub (y i) (y k) → h (y i) = true → h (y k) = true)
    {q : Word I → Bool} (hq : Positive q) : Commutes h y q := by
  have ord : ∀ u v, Row y u → Row y v →
      (Sub u v ∧ (h u = true → h v = true)) ∨
      (Sub v u ∧ (h v = true → h u = true)) := by
    intro u v hu hv
    rcases hu with ⟨(_|_), rfl⟩ | ⟨i, rfl⟩
    · left; simp [Sub, ends]
    · right; simp [Sub, ends]
    rcases hv with ⟨(_|_), rfl⟩ | ⟨k, rfl⟩
    · right; simp [Sub, ends]
    · left; simp [Sub, ends]
    rcases chain i k with a | a
    · exact .inl ⟨a, ordered i k a⟩
    · exact .inr ⟨a, ordered k i a⟩
  have good : ∀ f, Positive f →
      Row y (fun j => f (fun i => y i j)) ∧ Commutes h y f := by
    intro f hf
    induction hf with
    | const b => exact ⟨.inl ⟨b, rfl⟩, ends b⟩
    | wire i => exact ⟨.inr ⟨i, rfl⟩, rfl⟩
    | @meet f g _ _ af ag =>
      unfold Commutes at *
      dsimp only
      rw [← af.2, ← ag.2]
      rcases ord _ _ af.1 ag.1 with ⟨a, e⟩ | ⟨a, e⟩
      · rw [meet_eq a]
        exact ⟨af.1, (absorb e).1⟩
      · simp only [Bool.and_comm (f _), meet_eq a]
        exact ⟨ag.1, by rw [Bool.and_comm]; exact (absorb e).1⟩
    | @join f g _ _ af ag =>
      unfold Commutes at *
      dsimp only
      rw [← af.2, ← ag.2]
      rcases ord _ _ af.1 ag.1 with ⟨a, e⟩ | ⟨a, e⟩
      · rw [join_eq a]
        exact ⟨ag.1, (absorb e).2⟩
      · simp only [Bool.or_comm (f _), join_eq a]
        exact ⟨af.1, by rw [Bool.or_comm]; exact (absorb e).2⟩
  exact (good q hq).2

/-- Every positive single-output query commutes with every nonconstant
    increasing Boolean function iff the input rows form a chain. -/
theorem universal_iff (y : I → Word J) :
    (∀ h : Word J → Bool, (∀ b, h (fun _ => b) = b) → Inc h →
      ∀ q, Positive q → Commutes h y q) ↔
    (∀ i k, Sub (y i) (y k) ∨ Sub (y k) (y i)) := by
  constructor
  · intro every i k
    by_cases sub : Sub (y i) (y k)
    · exact .inl sub
    right
    intro l hl
    have two : ∀ j, y i j = true → y k j ≠ true → y i l = true := by
      intro j hj hk
      let h : Word J → Bool := fun z => z j && z l
      have inc : Inc h := by
        intro u v le eq
        have e := Bool.and_eq_true_iff.mp eq
        exact Bool.and_eq_true_iff.mpr ⟨le j e.1, le l e.2⟩
      have e := every h (by intro b; cases b <;> rfl) inc _
        (.join (.wire i) (.wire k))
      simpa [Commutes, h, hj, hl, Bool.eq_false_iff.mpr hk] using e.symm
    apply Classical.byContradiction
    intro ne
    apply sub
    intro j hj
    exact Classical.byContradiction (fun hk => ne (two j hj hk))
  · intro chain h ends inc q hq
    exact commute h y ends chain (fun _ _ => inc _ _) hq

/-- Positive probes on all multiplicity thresholds, for arbitrary counts. -/
theorem multiplicity (counts : J → Nat) (levels : I → Nat)
    (h : Word J → Bool) (ends : ∀ b, h (fun _ => b) = b) (inc : Inc h)
    {q : Word I → Bool} (hq : Positive q) :
    Commutes h (fun i j => decide (levels i ≤ counts j)) q := by
  apply (universal_iff _).2 _ h ends inc q hq
  intro i k
  simp only [Sub, decide_eq_true_eq]
  rcases Nat.le_total (levels i) (levels k) with a | a
  · exact .inr (fun _ b => Nat.le_trans a b)
  · exact .inl (fun _ b => Nat.le_trans a b)

#print axioms commute
#print axioms universal_iff
#print axioms multiplicity
end SharedQuery
