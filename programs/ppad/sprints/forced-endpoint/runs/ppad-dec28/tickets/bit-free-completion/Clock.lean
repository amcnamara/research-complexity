import Mathlib.Data.Nat.Find
import Mathlib.Tactic.Basic

/-! Mutual edges in a unary clock carrying data with strictly earlier inputs.
    Clocks are extended by zero past L. The fixed point test itself enforces
    that padding. The application supplies the local gates and their schedule. -/

namespace PrefixClock

abbrev Clock := ℕ → Bool

def prefixBits (k : ℕ) : Clock := fun j => decide (j < k)

def advance (L : ℕ) (t : Clock) : Clock
  | 0 => true
  | j + 1 => decide (j + 1 < L) && t j && t (j - 1)

def retreat (L : ℕ) (t : Clock) : Clock :=
  fun j => decide (j + 1 < L) && t (j + 1)

theorem classify (L : ℕ) (hL : 0 < L) (t : Clock)
    (h : retreat L (advance L t) = t) :
    ∃ k < L, t = prefixBits k := by
  have step (j : ℕ) (hj : t j = true) : j + 1 < L ∧ t (j - 1) = true := by
    have a := congrFun h j
    rw [hj] at a
    simp [retreat, advance] at a
    exact ⟨a.1, a.2.2⟩
  have tail : t (L - 1) = false := by
    cases he : t (L - 1) with
    | false => rfl
    | true => have := (step _ he).1; omega
  have ex : ∃ j, t j = false := ⟨_, tail⟩
  let k := Nat.find ex
  have hk : k ≤ L - 1 := Nat.find_min' ex tail
  refine ⟨k, by omega, ?_⟩
  have after : ∀ j, k ≤ j → t j = false := by
    intro j hj
    induction j, hj using Nat.le_induction with
    | base => exact Nat.find_spec ex
    | succ j _ ih =>
      cases he : t (j + 1) with
      | false => rfl
      | true => have ht : t j = true := (step _ he).2; simp [ih] at ht
  funext j
  by_cases hj : j < k
  · have hn : t j ≠ false := Nat.find_min ex hj
    cases ht : t j <;> simp_all only [prefixBits, hj, decide_true, not_true_eq_false]
  · simp [prefixBits, hj, after j (by omega)]

theorem advancePrefix {k L : ℕ} (hk : k < L) :
    advance L (prefixBits k) = prefixBits (k+1) := by
  funext j
  cases j with
  | zero => simp [advance, prefixBits]
  | succ j =>
    by_cases h : j < k
    · simp [advance, prefixBits, h, show j - 1 < k by omega, show j + 1 < L by omega]
    · simp [advance, prefixBits, h]

theorem retreatPrefix {k L : ℕ} (hk : k < L) :
    retreat L (prefixBits (k+1)) = prefixBits k := by
  funext j
  by_cases h : j < k
  · simp [retreat, prefixBits, h, show j + 1 < L by omega]
  · simp [retreat, prefixBits, h]

variable {I : Type}
abbrev Vertex (I : Type) := Clock × (I → Bool)

def visible (stage : I → ℕ) (value : I → Bool) (k : ℕ) (i : I) :=
  prefixBits k (stage i) && value i

def state (stage : I → ℕ) (value : I → Bool) (k : ℕ) : Vertex I :=
  (prefixBits k, visible stage value k)

def S (L : ℕ) (gate : (I → Bool) → Clock → I → Bool) (x : Vertex I) : Vertex I :=
  (advance L x.1, gate x.2 x.1)

def P (L : ℕ) (stage : I → ℕ) (x : Vertex I) : Vertex I :=
  (retreat L x.1, fun i => retreat L x.1 (stage i) && x.2 i)

theorem mutualEdges {L : ℕ} (hL : 0 < L) (stage : I → ℕ) (value : I → Bool)
    (gate : (I → Bool) → Clock → I → Bool)
    (next : ∀ k < L, gate (visible stage value k) (prefixBits k) =
      visible stage value (k+1))
    (forced : ∀ k < L, ∀ i, stage i < k → ∀ a : I → Bool,
      (∀ j, stage j < stage i → a j = value j) →
      gate a (prefixBits k) i = value i)
    (x y : Vertex I) :
    S L gate x = y ∧ P L stage y = x ↔
      ∃ k < L, x = state stage value k ∧ y = state stage value (k+1) := by
  have forward (k : ℕ) (hk : k < L) :
      S L gate (state stage value k) = state stage value (k+1) := by
    exact Prod.ext (advancePrefix hk) (next k hk)
  constructor
  · rintro ⟨rfl, hx⟩
    obtain ⟨k, hk, ht⟩ := classify L hL x.1 (congrArg Prod.fst hx)
    have update (i : I) : x.2 i = (prefixBits k (stage i) && gate x.2 (prefixBits k) i) := by
      have e := congrFun (congrArg Prod.snd hx.symm) i
      change x.2 i = (retreat L (advance L x.1) (stage i) && gate x.2 x.1 i) at e
      rw [ht, advancePrefix hk, retreatPrefix hk] at e
      exact e
    have data (d : ℕ) : ∀ i, stage i = d → x.2 i = visible stage value k i := by
      induction d using Nat.strong_induction_on with
      | h d ih =>
        intro i hd
        rw [update]
        by_cases hi : stage i < k
        · have prior : ∀ j, stage j < stage i → x.2 j = value j := by
            intro j hj
            rw [ih (stage j) (by omega) j rfl]
            simp [visible, prefixBits, show stage j < k by omega]
          rw [forced k hk i hi x.2 prior]
          rfl
        · simp [visible, prefixBits, hi]
    have atK : x = state stage value k := Prod.ext ht (funext (fun i => data _ i rfl))
    exact ⟨k, hk, atK, atK ▸ forward k hk⟩
  · rintro ⟨k, hk, rfl, rfl⟩
    refine ⟨forward k hk, Prod.ext (retreatPrefix hk) ?_⟩
    funext i
    change (retreat L (prefixBits (k+1)) (stage i) && visible stage value (k+1) i) =
      visible stage value k i
    rw [retreatPrefix hk]
    by_cases hi : stage i < k
    · simp [visible, prefixBits, hi, show stage i < k+1 by omega]
    · simp [visible, prefixBits, hi]

#print axioms classify
#print axioms mutualEdges

/-! Specialization with zero-based indices. The bits r(i+1) are prefix parities
    of the bank values at the first i+1 selected addresses. -/
inductive Cell (n : ℕ)
  | bank (j : Fin n)
  | saved (i : Fin n)
  | fetched (i : Fin n)
  | out (i : Fin n)

variable {n : ℕ}

def level : Cell n → ℕ
  | .bank _ => 0
  | .saved i | .fetched i => 2 * i.val + 1
  | .out i => 2 * i.val + 2

def run (b : Fin n → Bool) (addr : Fin n → Fin n) : ℕ → Bool
  | 0 => false
  | i+1 => if h : i < n then xor (run b addr i) (b (addr ⟨i, h⟩)) else false

def want (b : Fin n → Bool) (addr : Fin n → Fin n) : Cell n → Bool
  | .bank j => b j
  | .saved i => run b addr i.val
  | .fetched i => b (addr i)
  | .out i => run b addr (i.val + 1)

def previous (a : Cell n → Bool) (i : Fin n) : Bool :=
  if i.val = 0 then false else a (.out ⟨i.val - 1, by omega⟩)

def step (b : Fin n → Bool) (addr : Fin n → Fin n)
    (a : Cell n → Bool) (t : Clock) : Cell n → Bool
  | .bank j => b j
  | .saved i => t (2*i.val) && previous a i
  | .fetched i => t (2*i.val) && a (.bank (addr i))
  | .out i => xor (a (.saved i)) (a (.fetched i))

theorem earlier (b : Fin n → Bool) (addr : Fin n → Fin n)
    (i : Fin n) (a : Cell n → Bool)
    (h : ∀ j, level j < level (.saved i) → a j = want b addr j) :
    previous a i = run b addr i.val := by
  unfold previous
  split
  · rename_i hi
    simp [hi, run]
  · rw [h _ (by simp only [level]; omega)]
    simp only [want]
    congr 1
    omega

theorem pathEdges (b : Fin n → Bool) (addr : Fin n → Fin n) (x y : Vertex (Cell n)) :
    S (2*n+1) (step b addr) x = y ∧ P (2*n+1) level y = x ↔
      ∃ k < 2*n+1, x = state level (want b addr) k ∧ y = state level (want b addr) (k+1) := by
  apply mutualEdges (by omega)
  · intro k _
    funext j
    cases j with
    | bank j => simp [step, visible, prefixBits, level, want]
    | saved i =>
      by_cases hi : 2*i.val < k
      · have prev := earlier b addr i (visible level (want b addr) k) (by
          intro j hj
          change level j < 2 * i.val + 1 at hj
          simp [visible, prefixBits, show level j < k by omega])
        simp [step, visible, prefixBits, level, hi, prev, want]
      · simp [step, visible, prefixBits, level, hi, want]
    | fetched i =>
      by_cases hi : 2*i.val < k
      · simp [step, visible, prefixBits, level, want, hi, show 0 < k by omega]
      · simp [step, visible, prefixBits, level, want, hi]
    | out i =>
      by_cases hi : 2*i.val+1 < k
      · simp [step, visible, prefixBits, level, want, hi, run, i.isLt,
          show 2 * i.val + 2 < k + 1 by omega]
      · simp [step, visible, prefixBits, level, want, hi,
          show ¬ 2 * i.val + 2 < k + 1 by omega]
  · intro k _ j hj a before
    cases j with
    | bank j => rfl
    | saved i =>
      simp only [level] at hj
      simp [step, prefixBits, show 2*i.val < k by omega, earlier b addr i a before, want]
    | fetched i =>
      simp only [level] at hj
      simp [step, prefixBits, show 2*i.val < k by omega, before (.bank (addr i)) (by simp [level]), want]
    | out i =>
      simp [step, before (.saved i) (by simp [level]), before (.fetched i) (by simp [level]),
        want, run, i.isLt]

#print axioms pathEdges

end PrefixClock
