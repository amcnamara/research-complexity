import Std

/- Finite accounting for "How much can one free lookup read?".
   A link is between two consecutive global transitions. There are
   no private states at the two external endpoints. -/
namespace LookupBill

structure Link where
  crosses : Bool
  split : Bool
  advanced : Bool
  scratch : Bool
  erased : advanced = true → scratch = false
  mark : split = true → advanced = true

def Link.breaks (a : Link) := (a.crosses || a.split).toNat
def Link.long (a : Link) := (a.crosses || a.split).toNat * a.scratch.toNat
def Link.x (a : Link) := a.crosses.toNat
def Link.f (a : Link) := a.split.toNat

/-- Includes coincident crossings and marks. A break caused only by
    splitting local input has no scratch payload, regardless of its cap. -/
theorem linkCount (ls : List Link) :
    (ls.map Link.breaks).sum ≤ (ls.map Link.x).sum + (ls.map Link.f).sum ∧
    (ls.map Link.long).sum ≤ (ls.map Link.x).sum := by
  induction ls with
  | nil => simp
  | cons a ls ih =>
    have one : a.breaks ≤ a.x + a.f ∧ a.long ≤ a.x := by
      unfold Link.breaks Link.long Link.x Link.f
      cases x : a.crosses <;> cases f : a.split
      · simp
      · simp [a.erased (a.mark f)]
      · cases a.scratch <;> decide
      · simp [a.erased (a.mark f)]
    simp only [List.map_cons, List.sum_cons]
    omega

structure Window where
  visits : Nat
  used : Nat
  rows : Nat
  payloads : Nat
  images : Nat

def cost (B p s : Nat) (r : Window) :=
  32 * B * (1 + r.visits) + p * r.payloads + s * r.images

def sumField (f : Window → Nat) (rs : List Window) := (rs.map f).sum

theorem exactSum (B p s : Nat) (rs : List Window) :
    sumField (cost B p s) rs =
      32 * B * (rs.length + sumField Window.visits rs) +
      p * sumField Window.payloads rs + s * sumField Window.images rs := by
  unfold sumField
  induction rs with
  | nil => simp
  | cons a rs ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, ih, cost,
      Nat.mul_add, Nat.mul_one]
    omega

/-- s is the number of bits in a snapshot. The hypotheses connect the
    local records to global links. Payloads count long endpoints only. -/
theorem bill (B p s : Nat) (rs : List Window) (ls : List Link)
    (active : rs.length ≤ sumField Window.visits rs)
    (vis : sumField Window.visits rs ≤ 1 + (ls.map Link.breaks).sum)
    (ports : sumField Window.payloads rs ≤ 2 * (ls.map Link.long).sum)
    (images : sumField Window.images rs ≤ 2 * (ls.map Link.f).sum) :
    sumField (cost B p s) rs ≤
      64 * B * (1 + (ls.map Link.f).sum) +
      (64 * B + 2 * p) * (ls.map Link.x).sum + 2 * s * (ls.map Link.f).sum := by
  rw [exactSum]
  obtain ⟨ha,hb⟩ := linkCount ls
  have head := Nat.mul_le_mul_left (32 * B)
    (show rs.length + sumField Window.visits rs ≤
      2 * (1 + (ls.map Link.f).sum + (ls.map Link.x).sum) by omega)
  have priv := Nat.mul_le_mul_left p
    (show sumField Window.payloads rs ≤ 2 * (ls.map Link.x).sum by omega)
  have snaps := Nat.mul_le_mul_left s images
  rw [Nat.mul_left_comm p 2, ← Nat.mul_assoc] at priv
  rw [Nat.mul_left_comm s 2, ← Nat.mul_assoc] at snaps
  rw [← Nat.mul_assoc (32 * B) 2, Nat.mul_right_comm 32 B 2] at head
  have i : 32 * 2 = 64 := rfl
  rw [i] at head
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_assoc] at head priv snaps ⊢
  omega


private theorem deficient (rs : List Window) (f : Window → Nat)
    (small : 2 * sumField f rs < sumField Window.used rs) :
    ∃ r ∈ rs, 2 * f r < r.used := by
  unfold sumField at small
  induction rs with
  | nil => simp at small
  | cons a rs ih =>
    simp only [List.map_cons, List.sum_cons] at small
    by_cases h : 2 * f a < a.used
    · exact ⟨a, List.mem_cons_self, h⟩
    obtain ⟨r, hr, ok⟩ := ih (by omega)
    exact ⟨r, List.mem_cons_of_mem _ hr, ok⟩

/-- For a path with the three expenses each at most one eighth of the
    input, obtain a short record touching at most k/2 symbols. -/
theorem cheap (B k p s n : Nat) (rs : List Window) (ls : List Link)
    (pos : 0 < B) (nonempty : 0 < n)
    (partition : sumField Window.used rs = n)
    (cap : ∀ r ∈ rs, 16 * r.used ≤ B * k)
    (fragment : ∀ r ∈ rs, B * r.rows ≤ r.used + 2 * (B * r.visits))
    (active : rs.length ≤ sumField Window.visits rs)
    (vis : sumField Window.visits rs ≤ 1 + (ls.map Link.breaks).sum)
    (ports : sumField Window.payloads rs ≤ 2 * (ls.map Link.long).sum)
    (images : sumField Window.images rs ≤ 2 * (ls.map Link.f).sum)
    (headers : 8 * (64 * B * (1 + (ls.map Link.f).sum)) ≤ n)
    (walk : 8 * ((64 * B + 2 * p) * (ls.map Link.x).sum) ≤ n)
    (snap : 8 * (2 * s * (ls.map Link.f).sum) ≤ n) :
    ∃ r ∈ rs, 32 * B ≤ cost B p s r ∧
      2 * cost B p s r < r.used ∧ 2 * r.rows ≤ k := by
  have bound := bill B p s rs ls active vis ports images
  obtain ⟨r,hr,low⟩ := deficient rs (cost B p s) (by omega)
  have upper := cap r hr
  have touched := fragment r hr
  have width : 32 * B + 32 * (B * r.visits) ≤ cost B p s r := by
    simp only [cost, Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
    omega
  refine ⟨r, hr, by omega, low, ?_⟩
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm B 2]
  omega

/-- At a fixed length L, the list bins has at most one entry per code.
    Each entry counts source words assigned to it. The cylinder bound
    is an input here, so bins may be selected adaptively. -/
theorem grouped (L U : Nat) (bins : List Nat) (codes : bins.length ≤ 2 ^ L)
    (cylinder : ∀ a ∈ bins, a * 2 ^ (2*L) ≤ U) :
    bins.sum * 2 ^ L ≤ U := by
  have many : bins.sum * 2 ^ (2*L) ≤ bins.length * U := by
    clear codes
    induction bins with
    | nil => simp
    | cons a l ih =>
      have one := cylinder a List.mem_cons_self
      have rest := ih (fun x hx => cylinder x (List.mem_cons_of_mem _ hx))
      simp only [List.length_cons, List.sum_cons, Nat.add_mul, Nat.one_mul]
      omega
  have both := Nat.le_trans many (Nat.mul_le_mul_right U codes)
  rw [Nat.two_mul, Nat.pow_add, ← Nat.mul_assoc, Nat.mul_comm (2^L) U] at both
  exact Nat.le_of_mul_le_mul_right both (Nat.pow_pos (by decide))

/-- Finite union bound over lengths in increasing order, allowing
    missing lengths by taking an empty list. U counts all source words. -/
def Coded (U : Nat) : Nat → List (List Nat) → Prop
  | _, [] => True
  | L, bins :: rest =>
    bins.length ≤ 2 ^ L ∧ (∀ a ∈ bins, a * 2 ^ (2*L) ≤ U) ∧ Coded U (L+1) rest

theorem tail (U L : Nat) (table : List (List Nat)) (valid : Coded U L table) :
    (table.map List.sum).sum * 2 ^ L ≤ 2 * U := by
  induction table generalizing L with
  | nil => simp
  | cons bins rest ih =>
    rw [Coded] at valid
    have head := grouped L U bins valid.1 valid.2.1
    have suffix := ih (L+1) valid.2.2
    rw [Nat.pow_succ, ← Nat.mul_assoc] at suffix
    rw [List.map_cons, List.sum_cons, Nat.add_mul]
    omega

#print axioms linkCount
#print axioms bill
#print axioms cheap
#print axioms grouped
#print axioms tail

end LookupBill
