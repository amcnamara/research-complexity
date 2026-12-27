import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The good-center test, the product promises, and one-sided positive decoding. -/
namespace ReverseBox

/-- With a common priority order, two good points choosing different centers
are farther apart than the slack. In the cross case this certifies eligibility. -/
theorem eligible {α : Type*} (dist : α → α → ℝ) (priority : α → ℕ)
    (inj : Function.Injective priority)
    (sym : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z)
    (y z u v : α) (R slack b g B : ℝ)
    (goodY : dist y u + slack ≤ R) (goodZ : dist z v + slack ≤ R)
    (firstY : ∀ x, dist y x ≤ R → priority u ≤ priority x)
    (firstZ : ∀ x, dist z x ≤ R → priority v ≤ priority x)
    (diff : u ≠ v)
    (metric : dist y z = g + 2 * B) (scale : g + 2 * (b * g) ≤ slack) :
    b * g < B := by
  by_contra! fail
  have near : dist y z ≤ slack := by linarith
  have a : priority u ≤ priority v := firstY v (by linarith [tri y z v])
  have c : priority v ≤ priority u := firstZ u (by linarith [tri z y u, sym z y])
  exact diff (inj (le_antisymm a c))

/-- Little-endian, with bits represented by naturals zero and one. -/
def digit (n : ℕ) : ℕ → ℕ
  | 0 => n % 2
  | q+1 => digit (n / 2) q

theorem bitBound (n q : ℕ) : digit n q ≤ 1 := by
  induction q generalizing n with
  | zero => simp only [digit]; omega
  | succ q ih => exact ih (n / 2)

/-- The value of the first p supplied bits. -/
def decode : ℕ → (ℕ → ℕ) → ℕ
  | 0, _ => 0
  | p+1, Q => Q 0 + 2 * decode p (fun q => Q (q+1))

theorem exactCode (p n : ℕ) (fit : n < 2^p) : decode p (digit n) = n := by
  induction p generalizing n with
  | zero => simp only [pow_zero] at fit; simp only [decode]; omega
  | succ p ih =>
    rw [pow_succ] at fit
    have h : n / 2 < 2^p := by omega
    change n % 2 + 2 * decode p (digit (n / 2)) = n
    rw [ih (n / 2) h]
    omega

theorem decodeMono (p : ℕ) (Q Q' : ℕ → ℕ) (h : ∀ q < p, Q q ≤ Q' q) :
    decode p Q ≤ decode p Q' := by
  induction p generalizing Q Q' with
  | zero => exact Nat.le_refl _
  | succ p ih =>
    simp only [decode]
    exact Nat.add_le_add (h 0 (by omega))
      (Nat.mul_le_mul_left _ (ih _ _ (fun q hq => h (q+1) (by omega))))

/-- Each digit gives a rectangle. No pair in it can share a cell. -/
theorem different {α : Type*} (offset : α → ℕ) (u v : α) (q : ℕ)
    (one : digit (offset u) q = 1) (zero : digit (offset v) q = 0) :
    u ≠ v := by
  intro eq
  rw [eq, zero] at one
  contradiction

/-- Any completion of the digit promises works. Neither promise specifies
the answer at the other bits of the given point. -/
theorem correct (J N k p : ℕ) (Q : ℕ → ℕ) (bits : ∀ q < p, Q q ≤ 1)
    (fit : J+1 < 2^p) (bound : k ≤ J+1)
    (ones : k ≤ N → ∀ q < p, digit (J+1-k) q = 1 → Q q = 1)
    (zeros : N < k → ∀ q < p, digit (J+1-k) q = 0 → Q q = 0) :
    J+1 ≤ N + decode p Q ↔ k ≤ N := by
  have code := exactCode p (J+1-k) (by omega)
  constructor
  · intro yes
    by_contra! no
    have h : decode p Q ≤ decode p (digit (J+1-k)) := by
      apply decodeMono
      intro q hq
      have a := bits q hq
      have c := zeros no q hq
      omega
    omega
  · intro yes
    have h : decode p (digit (J+1-k)) ≤ decode p Q := by
      apply decodeMono
      intro q hq
      have a := bitBound (J+1-k) q
      have c := ones yes q hq
      omega
    omega

/-- Monotone tree of threshold leaves. The recursion uses the low digit
first. The positive expression at each split is G0 OR (Q AND G1). -/
def tree : ℕ → (ℕ → ℕ) → ℕ → ℕ → ℕ → Prop
  | 0, _, base, _, target => target ≤ base
  | p+1, Q, base, step, target =>
    tree p (fun q => Q (q+1)) base (2*step) target ∨
      (Q 0 = 1 ∧ tree p (fun q => Q (q+1)) (base+step) (2*step) target)

theorem treeOK (p : ℕ) (Q : ℕ → ℕ) (base step target : ℕ)
    (bits : ∀ q < p, Q q ≤ 1) :
    tree p Q base step target ↔ target ≤ base + step * decode p Q := by
  induction p generalizing Q base step with
  | zero => simp [tree, decode]
  | succ p ih =>
    have tail : ∀ q < p, Q (q+1) ≤ 1 := fun q hq => bits (q+1) (by omega)
    have b := bits 0 (by omega)
    rw [tree, ih _ base _ tail, ih _ (base+step) _ tail, decode, Nat.mul_add,
      ← Nat.mul_assoc, Nat.mul_comm step 2]
    rcases (show Q 0 = 0 ∨ Q 0 = 1 by omega) with h | h <;> simp [h]
    omega

/-- A local cut exists as soon as empirical counts separate pairs in each
cell. This includes cells missing all winners or all losers. -/
theorem cuts {α β : Type*} (J : ℕ) (N : α → ℕ) (win : α → Prop) (cell : α → β)
    (bound : ∀ x, N x ≤ J)
    (sep : ∀ y z, win y → ¬win z → cell y = cell z → N z < N y) :
    ∃ k : β → ℕ, (∀ c, k c ≤ J+1) ∧ (∀ x, k (cell x) ≤ N x ↔ win x) := by
  classical
  let cand (c : β) (t : ℕ) := t = J+1 ∨ ∃ y, win y ∧ cell y = c ∧ N y = t
  have top (c : β) : cand c (J+1) := Or.inl rfl
  have ex (c : β) : ∃ t, cand c t := ⟨_, top c⟩
  refine ⟨fun c => Nat.find (ex c), fun c => Nat.find_min' (ex c) (top c), ?_⟩
  intro x
  constructor
  · intro h
    by_contra no
    change Nat.find (ex (cell x)) ≤ N x at h
    rcases Nat.find_spec (ex (cell x)) with high | ⟨y, hy, same, eq⟩
    · have := bound x
      omega
    · have := sep y x hy no same
      omega
  · intro yes
    exact Nat.find_min' (ex (cell x)) (Or.inr ⟨x, yes, rfl, rfl⟩)

/-- Under the local ordering, fix all offsets before receiving the answers
of any separators. For each good point the positive tree recovers its label. -/
theorem partition {α β : Type*} (J p : ℕ) (fit : J+1 < 2^p)
    (N : α → ℕ) (win good : α → Prop) (cell : α → β)
    (bound : ∀ x, N x ≤ J)
    (sep : ∀ y z, win y → ¬win z → cell y = cell z → N z < N y) :
    ∃ offset : β → ℕ, (∀ c, offset c ≤ J+1) ∧
      ∀ Q : α → ℕ → ℕ, (∀ x q, q < p → Q x q ≤ 1) →
        (∀ x, good x → win x → ∀ q < p, digit (offset (cell x)) q = 1 → Q x q = 1) →
        (∀ x, good x → ¬win x → ∀ q < p, digit (offset (cell x)) q = 0 → Q x q = 0) →
        ∀ x, good x → (tree p (Q x) (N x) 1 (J+1) ↔ win x) := by
  obtain ⟨k, hk, cut⟩ := cuts J N win cell bound sep
  refine ⟨fun c => J+1-k c, fun c => Nat.sub_le _ _, ?_⟩
  intro Q bits on off x hx
  rw [treeOK _ _ _ _ _ (bits x), one_mul, ← cut x]
  apply correct J (N x) (k (cell x)) p (Q x) (bits x) fit (hk (cell x))
  · exact fun h => on x hx ((cut x).mp h)
  · exact fun h => off x hx (fun hw => Nat.not_le.mpr h ((cut x).mpr hw))

#print axioms eligible
#print axioms different
#print axioms correct
#print axioms treeOK
#print axioms cuts
#print axioms partition

end ReverseBox
