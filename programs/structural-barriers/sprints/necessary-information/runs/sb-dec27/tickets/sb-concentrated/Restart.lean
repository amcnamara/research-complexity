import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.List.Basic
import Mathlib.Data.List.Count
import Mathlib.Data.List.TakeDrop
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.ModEq

namespace OrderedRestart

/- M is cumulative work movement on the blank run, recorded just
   before each fresh request. It need not have bounded increments. -/
def bin (M : ℕ → ℕ) (H j : ℕ) : ℕ := (j + M j) / H

variable {M : ℕ → ℕ} {H p j : ℕ}

theorem span (hH : 0 < H) (hp : p ≤ j) (hm : M p ≤ M j)
    (hb : bin M H p = bin M H j) :
    (j - p) + (M j - M p) < H := by
  unfold bin at hb
  have h₁ := Nat.div_add_mod (p + M p) H
  have h₂ := Nat.div_add_mod (j + M j) H
  rw [hb] at h₁
  have h₃ := Nat.mod_lt (j + M j) hH
  omega

theorem copies (S : Finset ℕ) (N T : ℕ) (hH : 0 < H)
    (hS : ∀ i ∈ S, i ≤ N ∧ M i ≤ T) :
    (S.image (bin M H)).card ≤ (N + T) / H + 1 := by
  have sub : S.image (bin M H) ⊆ Finset.range ((N+T) / H + 1) := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    obtain ⟨u, v⟩ := hS i hi
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le ((Nat.le_div_iff_mul_le hH).mpr
      ((Nat.div_mul_le_self (i+M i) H).trans (Nat.add_le_add u v))))
  exact (Finset.card_le_card sub).trans_eq (Finset.card_range _)

/- Each earlier signed slot occurs once in the subsequence. The copy
   stores the count before its strip. The mark counts neither itself
   nor the later slots interleaved in the strip. -/
theorem strip_rank (before segment : List Bool) (u e : ℕ)
    (h : e = before.count true) :
    (e + (segment.take u).count true) / 2 =
      (((before ++ segment).take (before.length+u)).count true) / 2 := by
  rw [h, List.take_append, List.count_append]

theorem blocks (first last q : ℕ) (hq : 0 < q) (hle : first ≤ last)
    (width : last - first ≤ H) :
    last / q + 1 - first / q ≤ 2 + H / q := by
  have h₁ := Nat.div_add_mod first q
  have h₂ := Nat.div_add_mod last q
  have h₃ := Nat.div_add_mod H q
  have h₄ := Nat.mod_lt first hq
  have h₅ := Nat.mod_lt H hq
  have h₆ := Nat.zero_le (H / q)
  by_contra! over
  have enough : first / q + H / q + 2 ≤ last / q := by omega
  have big := Nat.mul_le_mul_left q enough
  rw [Nat.mul_add, Nat.mul_add] at big
  omega

theorem balance (a R m G : ℕ) (hg : G ≤ m)
    (scale : a * R ≤ G * G) (width : H * G ≤ m + G) :
    m * G + a * H * R ≤ 3 * (m * G) := by
  have h : a * H * R ≤ 2 * (m * G) := by
    calc
      a * H * R = H * (a * R) := by ring
      _ ≤ H * (G * G) := Nat.mul_le_mul_left _ scale
      _ = H * G * G := by ring
      _ ≤ (m + m) * G := Nat.mul_le_mul_right _ (width.trans (Nat.add_le_add_left hg _))
      _ = 2 * (m * G) := by ring
  omega

abbrev Word := List Bool

def toggle (d : Bool) : Word → Word
  | [] => []
  | [x] => [x ^^ d]
  | x :: y :: ys => x :: toggle d (y :: ys)

theorem toggle_length (d : Bool) (w : Word) : (toggle d w).length = w.length := by
  induction w with
  | nil => rfl
  | cons x xs ih =>
    cases xs with
    | nil => rfl
    | cons y ys => simp only [toggle, List.length_cons, ih]

theorem prefix_unchanged (d : Bool) (pre tail : Word) (ht : tail ≠ []) :
    toggle d (pre ++ tail) = pre ++ toggle d tail := by
  induction pre with
  | nil => rfl
  | cons x xs ih =>
    rw [List.cons_append, List.cons_append, ← ih]
    have hn : xs ++ tail ≠ [] := by simp [ht]
    cases hs : xs ++ tail with
    | nil => contradiction
    | cons y ys => rfl

/- One letter transition includes pauses until the next request.
   An early halt can be made absorbing for this abstract identity. -/
variable {C : Type}

def run (step : C → Bool → C) (c : C) (w : Word) := w.foldl step c

def snapshot (step : C → Bool → C) (c : C) (p : ℕ) :=
  run step c (List.replicate p false)

theorem restart (step : C → Bool → C) (c : C) (hp : p ≤ j)
    (tail : Word) (d : Bool) :
    run step (run step (snapshot step c p) (List.replicate (j-p) false))
        (toggle d (true :: tail)) =
      run step c (toggle d (List.replicate j false ++ true :: tail)) := by
  rw [prefix_unchanged _ _ _ (by simp)]
  unfold snapshot run
  have hc : List.replicate p false ++ List.replicate (j-p) false =
      List.replicate j false := by rw [← List.replicate_add, Nat.add_sub_of_le hp]
  rw [← hc]
  simp only [List.foldl_append]

theorem slot_unique (base r s P : ℕ) (hr : r < P) (hs : s < P)
    (same : (base+r) % P = (base+s) % P) : r = s :=
  (Nat.ModEq.add_left_cancel' base (show base+r ≡ base+s [MOD P] from same)).eq_of_lt_of_lt hr hs

def parity : Word → Bool
  | [] => false
  | x :: xs => x ^^ parity xs

theorem parity_toggle (d : Bool) (w : Word) (hw : w ≠ []) :
    parity (toggle d w) = (parity w ^^ d) := by
  induction w with
  | nil => contradiction
  | cons x xs ih =>
    cases xs with
    | nil => cases x <;> cases d <;> rfl
    | cons y ys =>
      rw [toggle, parity, ih (by simp)]
      simp only [parity, Bool.xor_assoc]

/- parse returns the row-column key and the combined sign, or none
   if the selectors or their mirrors fail. No assumption on parse
   or on the proposed correction is used on a faulty word. -/
variable {Key : Type} {n m : ℕ}
variable (parse : Word → Option (Key × Bool)) (A B : Key → Bool)

def signed (n m : ℕ) (parse : Word → Option (Key × Bool)) (A : Key → Bool) (w : Word) :=
  w.length = n + m ∧ ∃ x s, parse (w.take n) = some (x, s) ∧ parity (w.drop n) = (A x ^^ s)

theorem xor_transfer (a b s t : Bool) :
    (t ^^ (a ^^ b)) = (a ^^ s) ↔ t = (b ^^ s) := by
  cases a <;> cases b <;> cases s <;> cases t <;> decide

theorem verdict (w : Word) (d : Bool) (hm : 0 < m)
    (good : ∀ x s, w.length = n+m → parse (w.take n) = some (x,s) → d = (A x ^^ B x)) :
    signed n m parse A (toggle d w) ↔ signed n m parse B w := by
  unfold signed
  rw [toggle_length]
  by_cases hw : w.length = n + m
  · have ht : w.drop n ≠ [] := by
      intro he
      have hlen : (w.drop n).length = w.length - n := List.length_drop
      rw [he, List.length_nil] at hlen
      omega
    have hn : (w.take n).length = n := by rw [List.length_take, min_eq_left (by omega)]
    have split := prefix_unchanged d (w.take n) (w.drop n) ht
    rw [List.take_append_drop] at split
    have key : (toggle d w).take n = w.take n := by
      rw [split]
      have h : (w.take n ++ toggle d (w.drop n)).take (w.take n).length =
        w.take n := List.take_left
      rwa [hn] at h
    have payload : (toggle d w).drop n = toggle d (w.drop n) := by
      rw [split]
      have h : (w.take n ++ toggle d (w.drop n)).drop (w.take n).length =
        toggle d (w.drop n) := List.drop_left
      rwa [hn] at h
    rw [key, payload, parity_toggle _ _ ht]
    constructor
    · rintro ⟨_, x, s, hp, ht'⟩
      rw [good x s hw hp] at ht'
      exact ⟨hw, x, s, hp, (xor_transfer _ _ _ _).mp ht'⟩
    · rintro ⟨_, x, s, hp, ht'⟩
      refine ⟨hw, x, s, hp, ?_⟩
      rw [good x s hw hp]
      exact (xor_transfer _ _ _ _).mpr ht'
  · simp [hw]

/- accept includes the permanent marker and any moves through halt. -/
theorem joined (step : C → Bool → C) (c : C) (accept : C → Prop)
    (source : ∀ w, accept (run step c w) ↔ signed n m parse A w)
    (hp : p ≤ j) (tail : Word) (d : Bool) (hm : 0 < m)
    (good : ∀ x s, (List.replicate j false ++ true :: tail).length = n+m →
      parse ((List.replicate j false ++ true :: tail).take n) = some (x,s) →
      d = (A x ^^ B x)) :
    accept (run step (run step (snapshot step c p) (List.replicate (j-p) false))
        (toggle d (true :: tail))) ↔
      signed n m parse B (List.replicate j false ++ true :: tail) := by
  rw [restart step c hp, source]
  exact verdict parse A B _ d hm good

#print axioms span
#print axioms copies
#print axioms strip_rank
#print axioms blocks
#print axioms balance
#print axioms restart
#print axioms slot_unique
#print axioms verdict
#print axioms joined
end OrderedRestart
