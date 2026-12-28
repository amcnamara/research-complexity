import Matching

/-! A public choice of a matching from one column. At a state with no such
choice, every column has a small set of exceptions. The only use of the true
set in the update is via the message bit. -/
noncomputable section
namespace PairScores
open Classical

variable {I Ω Y : Type*} [Fintype Ω]

structure Pack (p : Law Ω) (v : I → Ω → Bool) (A : Finset I) (t : ℕ) where
  idx : Fin t → Bool → I
  mem : ∀ k a, idx k a ∈ A
  disjoint : ∀ k l a b, idx k a = idx l b → k = l ∧ a = b
  far : ∀ k, 1/4 ≤ dist p (v (idx k false)) (v (idx k true))

def Small (p : Law Ω) (v : I → Ω → Bool) (A : Finset I) (t : ℕ) : Prop :=
  ∃ E : Finset I, E.card < 2*t ∧
    ∀ i ∈ A, i ∉ E → ∀ j ∈ A, j ∉ E → dist p (v i) (v j) < 1/4

theorem packOrSmall (p : Law Ω) (v : I → Ω → Bool) (t : ℕ) (A : Finset I) :
    Nonempty (Pack p v A t) ∨ Small p v A t := by
  induction t generalizing A with
  | zero =>
    exact Or.inl ⟨⟨fun k => Fin.elim0 k, fun k => Fin.elim0 k, fun k => Fin.elim0 k,
      fun k => Fin.elim0 k⟩⟩
  | succ t ih =>
    by_cases existsPair : ∃ i ∈ A, ∃ j ∈ A, 1/4 ≤ dist p (v i) (v j)
    · obtain ⟨i, hi, j, hj, far⟩ := existsPair
      have diff : i ≠ j := by
        intro he
        subst j
        norm_num [dist, hit, const] at far
      let B := (A.erase i).erase j
      rcases ih B with ok | ⟨e, size, cluster⟩
      · let b := Classical.choice ok
        let head : Bool → I := fun a => if a then j else i
        let row : Fin (t+1) → Bool → I := Fin.cases head b.idx
        have off : ∀ k a, b.idx k a ≠ j ∧ b.idx k a ≠ i ∧ b.idx k a ∈ A := by
          intro k a
          simpa [B] using b.mem k a
        have separate : ∀ k a c, head a ≠ b.idx k c := by
          intro k a c
          rcases off k c with ⟨nj, ni, _⟩
          cases a
          · exact Ne.symm ni
          · exact Ne.symm nj
        refine Or.inl ⟨⟨row, ?_, ?_, ?_⟩⟩
        · intro k a
          cases k using Fin.cases with
          | zero => cases a <;> simp [row, head, hi, hj]
          | succ k => simpa [row] using (off k a).2.2
        · intro k l a c
          cases k using Fin.cases with
          | zero =>
            cases l using Fin.cases with
            | zero => cases a <;> cases c <;> simp [row, head, diff, Ne.symm diff]
            | succ l => simp [row, separate l a c]
          | succ k =>
            cases l using Fin.cases with
            | zero => simp [row, Ne.symm (separate k c a)]
            | succ l => simpa [row] using b.disjoint k l a c
        · intro k
          cases k using Fin.cases with
          | zero => simpa [row, head] using far
          | succ k => simpa [row] using b.far k
      · refine Or.inr ⟨insert i (insert j e), ?_, ?_⟩
        · have h₁ := Finset.card_insert_le i (insert j e)
          have h₂ := Finset.card_insert_le j e
          omega
        · intro a ha na c hc nc
          simp only [Finset.mem_insert, not_or] at na nc
          exact cluster a (by simp [B, na.1, na.2.1, ha]) na.2.2
            c (by simp [B, nc.1, nc.2.1, hc]) nc.2.2
    · refine Or.inr ⟨∅, by simp, ?_⟩
      intro a ha _ c hc _
      exact lt_of_not_ge fun e => existsPair ⟨a, ha, c, hc, e⟩

structure Table (I Y Ω : Type*) where
  active : Y → I → Prop
  val : Y → I → Ω → Bool

namespace Table

variable [Fintype I] [DecidableEq I] (T : Table I Y Ω) (p : Law Ω) (t : ℕ)

def remaining (s : Board I) (y : Y) :=
  Finset.univ.filter fun i => T.active y i ∧ 0 < s.h i

structure Job (s : Board I) where
  col : Y
  edges : Pack p (T.val col) (T.remaining s col) t

def plan (s : Board I) : Option (T.Job p t s) :=
  if h : Nonempty (T.Job p t s) then some (Classical.choice h) else none

def Good (truth : I → Prop) : Prop :=
  ∀ y i j, T.active y i → truth i → T.active y j → truth j →
    dist p (T.val y i) (T.val y j) ≤ 6/100

variable {T p t} {s : Board I} {truth : I → Prop}

def Job.make (job : T.Job p t s) (good : T.Good p truth) (msg : Ω → Bool)
    (chosen : (∀ i, T.active job.col i → ¬ truth i) ∨
      ∃ j, T.active job.col j ∧ truth j ∧ msg = T.val job.col j) :
    Batch p truth s t where
  active := T.active job.col
  val := T.val job.col
  diameter := good job.col
  msg := msg
  chosen := chosen
  atRow := job.edges.idx
  disjoint := job.edges.disjoint
  present k a := (Finset.mem_filter.mp (job.edges.mem k a)).2.1
  kept k a := (Finset.mem_filter.mp (job.edges.mem k a)).2.2
  far := job.edges.far

def Job.send (job : T.Job p t s) (good : T.Good p truth) : Batch p truth s t :=
  if h : ∃ i, T.active job.col i ∧ truth i then
    job.make good (T.val job.col h.choose)
      (Or.inr ⟨h.choose, h.choose_spec.1, h.choose_spec.2, rfl⟩)
  else job.make good (fun _ => false) (Or.inl fun i hi th => h ⟨i, hi, th⟩)

def Job.read (job : T.Job p t s) (m : Bool) : Batch p (fun _ => False) s t :=
  job.make (fun _ _ _ _ no => no.elim) (fun _ => m) (Or.inl fun _ _ => id)

def play (t : ℕ) (good : T.Good p truth) : Policy p truth t :=
  fun x => (T.plan p t x).map (fun job => job.send good)

def sent (t : ℕ) (good : T.Good p truth) (x : Board I) (r : Ω) : Bool :=
  match play t good x with
  | none => false
  | some b => b.msg r

def replay (T : Table I Y Ω) (p : Law Ω) (t : ℕ) (x : Board I) (r : Ω) (m : Bool) : Board I :=
  match T.plan p t x with
  | none => x
  | some job => (job.read m).move r

/-- The observer step, including the choice of column and matching,
uses only common data, the sample and one bit. -/
theorem oneBit (good : T.Good p truth) (x : Board I) (r : Ω) :
    T.replay p t x r (sent t good x r) = next (play t good) x r := by
  unfold replay sent next play
  cases h : T.plan p t x with
  | none => rfl
  | some job =>
    change (job.read ((job.send good).msg r)).move r = (job.send good).move r
    by_cases has : ∃ i, T.active job.col i ∧ truth i
    · simp only [Job.send, dif_pos has]
      rfl
    · simp only [Job.send, dif_neg has]
      rfl

def trace (t : ℕ) (good : T.Good p truth) (x : Board I) : List Ω → Board I
  | [] => x
  | r :: rs => trace t good (next (play t good) x r) rs

def encode (t : ℕ) (good : T.Good p truth) (x : Board I) : List Ω → List Bool
  | [] => []
  | r :: rs => sent t good x r :: encode t good (next (play t good) x r) rs

def decode (T : Table I Y Ω) (p : Law Ω) (t : ℕ) (x : Board I) :
    List Ω → List Bool → Board I
  | r :: rs, m :: ms => decode T p t (T.replay p t x r m) rs ms
  | _, _ => x

/-- The entire forward string works with a decoder independent of the truth set. -/
theorem wholeString (good : T.Good p truth) (x : Board I) (rs : List Ω) :
    (encode t good x rs).length = rs.length ∧
    T.decode p t x rs (encode t good x rs) = trace t good x rs := by
  induction rs generalizing x with
  | nil => exact ⟨rfl, rfl⟩
  | cons r rs ih =>
    obtain ⟨len, eq⟩ := ih (next (play t good) x r)
    simp only [encode, List.length_cons, len, decode, oneBit, trace, eq, and_self]

omit [DecidableEq I] in
theorem stopped (good : T.Good p truth) (x : Board I)
    (stop : live (play t good) x = false) :
    ∀ y, Small p (T.val y) (T.remaining x y) t := by
  intro y
  rcases packOrSmall p (T.val y) t (T.remaining x y) with ok | done
  · have existsJob : Nonempty (T.Job p t x) := ⟨⟨y, Classical.choice ok⟩⟩
    simp [live, play, plan, existsJob] at stop
  · exact done

theorem tableProtocol [Nonempty I] (good : T.Good p truth) (L : ℕ)
    (large : 26000000 * Fintype.card I ≤ L * t) :
    iterate p (next (play t good)) (bit (live (play t good))) L (startBoard I) ≤ 1/100000 ∧
    ∀ i, truth i → iterate p (next (play t good)) (lost (fun x => x.h i)) L
      (startBoard I) < 1/1000000 :=
  protocol (play t good) L large

#print axioms PairScores.packOrSmall
#print axioms oneBit
#print axioms wholeString
#print axioms stopped
#print axioms tableProtocol
end Table
end PairScores
