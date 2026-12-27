import Mathlib.Data.Fintype.Card

/-!
A Boolean table through M. A cut sees a partial sum followed by a
nonnegative continuation. All messages are exact. Neither the clock
compiler nor the arithmetic of the optional roots is assumed in this file.
-/
namespace UnaryCuts

def Same (f : ℕ → Bool) (M i j : ℕ) : Prop :=
  ∀ z, i + z ≤ M → j + z ≤ M → f (i + z) = f (j + z)

def First (f : ℕ → Bool) (M K : ℕ) : Prop :=
  (∃ c, c < K ∧ Same f M c K) ∧
    ∀ i j, i < j → j < K → ¬Same f M i j

variable {f : ℕ → Bool} {M K : ℕ}

theorem firstExists (f : ℕ → Bool) (M : ℕ) : ∃ K, First f M K := by
  classical
  have h : ∃ j, ∃ i, i < j ∧ Same f M i j :=
    ⟨M+1, 0, by omega, fun z _ hz => by omega⟩
  exact ⟨Nat.find h, Nat.find_spec h, fun i j hij hj same =>
    Nat.find_min h hj ⟨i, hij, same⟩⟩

theorem oneCut (first : First f M K) {α : Type} [Fintype α]
    (send : ℕ → α) (read : α → ℕ → Bool)
    (ok : ∀ i z, i + z ≤ M → read (send i) z = f (i+z)) :
    K ≤ Fintype.card α := by
  have sep : ∀ i j, i < j → j < K → send i ≠ send j := by
    intro i j hij hj he
    apply first.2 i j hij hj
    intro z hi hz
    rw [← ok i z hi, ← ok j z hz, he]
  have inj : Function.Injective (fun i : Fin K => send i.val) := by
    intro i j he
    apply Fin.ext
    rcases lt_trichotomy i.val j.val with h|h|h
    · exact (sep _ _ h j.isLt he).elim
    · exact h
    · exact (sep _ _ h i.isLt he.symm).elim
  simpa only [Fintype.card_fin] using Fintype.card_le_of_injective _ inj

def step (c a : Fin K) : Fin K :=
  if h : a.val + 1 < K then ⟨a.val+1, h⟩ else c

def run (c a : Fin K) : ℕ → Fin K
  | 0 => a
  | n+1 => step c (run c a n)

def label (c : Fin K) (n : ℕ) : Fin K :=
  run c ⟨0, Nat.zero_lt_of_lt c.isLt⟩ n

theorem append (c : Fin K) (x y : ℕ) :
    run c (label c x) y = label c (x+y) := by
  induction y with
  | zero => rfl
  | succ y ih => change step c (run c (label c x) y) = step c (label c (x+y))
                 rw [ih]

theorem small (c : Fin K) (x : ℕ) (h : x < K) : (label c x).val = x := by
  induction x with
  | zero => rfl
  | succ x ih =>
    change (step c (label c x)).val = _
    have hh := ih (by omega)
    simp only [step, hh, dif_pos h]

def merge (c a b : Fin K) : Fin K := run c a b.val

theorem join (c : Fin K) (x y : ℕ) :
    merge c (label c x) (label c y) = label c (x+y) := by
  have ret : label c (label c y).val = label c y :=
    Fin.ext (small c _ (label c y).isLt)
  rw [merge, append, Nat.add_comm x, ← append, ret, append, Nat.add_comm y x]

theorem shared (c : Fin K) (loop : Same f M c.val K) (n : ℕ) :
    ∀ z, n+z ≤ M → f ((label c n).val + z) = f (n+z) := by
  induction n with
  | zero => intro z _; rfl
  | succ n ih =>
    intro z hz
    have aux := ih (z+1) (by omega)
    have bound : (label c n).val ≤ n := by
      by_cases h : n < K
      · exact le_of_eq (small c n h)
      · omega
    have nxt : f ((label c n).val + 1 + z) = f (n+1+z) := by
      convert aux using 2 <;> omega
    change f ((step c (label c n)).val + z) = _
    unfold step
    split
    · exact nxt
    · have eq : (label c n).val + 1 = K := by omega
      rw [eq] at nxt
      exact (loop z (by omega) (by omega)).trans nxt

theorem attain (first : First f M K) :
    ∃ c : Fin K, ∀ x y, x+y ≤ M →
      f (merge c (label c x) (label c y)).val = f (x+y) := by
  obtain ⟨j, hj, h⟩ := first.1
  let c : Fin K := ⟨j, hj⟩
  refine ⟨c, ?_⟩
  intro x y hxy
  rw [join]
  simpa using shared (f := f) c h (x+y) 0 (by omega)

-- A unique consecutive pair of ones rules out every collision up to its left end.
def Gap (f : ℕ → Bool) (a g : ℕ) : Prop :=
  f a = true ∧ f (a+g) = true ∧ ∀ z, 0 < z → z < g → f (a+z) = false

theorem gapBound (first : First f M K) {a g : ℕ} (fit : a+g ≤ M)
    (pair : Gap f a g) (unique : ∀ b, b < a → ¬Gap f b g) : a < K := by
  by_contra contra
  obtain ⟨c, hc, same⟩ := first.1
  let b := c + (a-K)
  have move : ∀ z, z ≤ g → f (b+z) = f (a+z) := by
    intro z hz
    have e := same (a-K+z) (by omega) (by omega)
    rw [show K+(a-K+z) = a+z by omega, ← Nat.add_assoc] at e
    exact e
  apply unique b (by omega)
  have h0 := move 0 (by omega)
  simp only [Nat.add_zero] at h0
  exact ⟨h0.trans pair.1, (move g le_rfl).trans pair.2.1,
    fun z pos lt => (move z lt.le).trans (pair.2.2 z pos lt)⟩

#print axioms firstExists
#print axioms oneCut
#print axioms join
#print axioms attain
#print axioms gapBound
end UnaryCuts

namespace UnaryCuts

variable {f : ℕ → Bool} {M K : ℕ}

/-- Any valid earlier return bounds the size of the common state set. -/
theorem viaReturn (first : First f M K) {i j : ℕ}
    (lt : i < j) (same : Same f M i j) : K ≤ j := by
  by_contra! bad
  exact first.2 i j lt bad same

/-- With the last two isolated peaks, no earlier peak has h preceding
zeros. Their preceding gaps are respectively h and g, and M-L < g. -/
theorem shortTail (first : First f M K) (L g h : ℕ)
    (pos : 0 < h) (hg : h < g) (room : g+h ≤ L)
    (hit : L ≤ M) (short : M < L+g)
    (last : ∀ x, L-g < x → x ≤ M → (f x = true ↔ x = L))
    (prev : ∀ x, L-g-h < x → x < L → (f x = true ↔ x = L-g))
    (dense : ∀ y, h ≤ y → y < L → f y = true →
      ∃ t, 0 < t ∧ t ≤ h ∧ f (y-t) = true) :
    K = L+1-h ∧ Same f M (L+1-h-g) (L+1-h) := by
  have same : Same f M (L+1-h-g) (L+1-h) := by
    intro z _ hz
    apply Bool.eq_iff_iff.mpr
    rw [prev _ (by omega) (by omega), last _ (by omega) hz]
    omega
  have upper := viaReturn first (by omega) same
  refine ⟨?_, same⟩
  by_contra ne
  obtain ⟨i, hi, eq⟩ := first.1
  let y := i + (L-K)
  have copy : ∀ t, t ≤ h → (f (y-t) = true ↔ t = 0) := by
    intro t ht
    have matchAt := eq (L-K-t) (by omega) (by omega)
    rw [show i+(L-K-t) = y-t by omega, show K+(L-K-t) = L-t by omega] at matchAt
    rw [matchAt, last _ (by omega) (by omega)]
    omega
  have yes : f y = true := (copy 0 (by omega)).mpr rfl
  obtain ⟨t, ht, th, ht'⟩ := dense y (by omega) (by omega) yes
  exact ht.ne' ((copy t th).mp ht')

/-- If the final zero run has length at least g and no earlier run does,
the first return is the second position in that run. -/
theorem longTail (first : First f M K) (L g : ℕ) (long : L+g ≤ M)
    (zeros : ∀ x, L < x → x ≤ M → f x = false)
    (dense : ∀ x, x ≤ L → ∃ z, z < g ∧ f (x+z) = true) :
    K = L+2 ∧ Same f M (L+1) (L+2) := by
  have same : Same f M (L+1) (L+2) := by
    intro z h1 h2
    rw [zeros _ (by omega) h1, zeros _ (by omega) h2]
  have upper := viaReturn first (by omega) same
  refine ⟨?_, same⟩
  by_contra ne
  obtain ⟨i, hi, eq⟩ := first.1
  obtain ⟨z, zg, hz⟩ := dense (i+(L+1-K)) (by omega)
  have matchAt := eq (L+1-K+z) (by omega) (by omega)
  rw [← Nat.add_assoc, hz, zeros _ (by omega) (by omega)] at matchAt
  contradiction

#print axioms shortTail
#print axioms longTail
end UnaryCuts
