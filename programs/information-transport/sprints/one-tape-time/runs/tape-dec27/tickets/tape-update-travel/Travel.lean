import Std

/- All slot coordinates are signed, so the left sentinel has coordinate -1.
   B is the new block size, F the ratio of old to new block sizes. -/
namespace Bracket

theorem span {l r B : Int} (pos : 0 < B) (ok : r / B - l / B = 2) :
    B + 1 ≤ r - l ∧ r - l ≤ 3 * B - 1 := by
  have e := congrArg (fun x => B * x) ok
  change B * (r / B - l / B) = B * 2 at e
  rw [Int.mul_sub] at e
  have a := Int.ediv_add_emod l B
  have b := Int.ediv_add_emod r B
  have c := Int.emod_nonneg l (by omega : B ≠ 0)
  have d := Int.emod_nonneg r (by omega : B ≠ 0)
  have f := Int.emod_lt_of_pos l pos
  have g := Int.emod_lt_of_pos r pos
  omega

def check (l r B F : Int) : Int :=
  ((r / B) % (4 * F) - (l / B) % (4 * F)) % (4 * F)

theorem exactCheck {lo hi l r B F : Int} (pos : 0 < B) (big : 0 < F)
    (old : hi / (B * F) - lo / (B * F) = 2)
    (left : lo ≤ l) (right : r ≤ hi) (ord : l ≤ r) :
    check l r B F = r / B - l / B := by
  have top := (span (Int.mul_pos pos big) old).2
  have low := Int.ediv_le_ediv pos ord
  have bound : r / B - l / B ≤ 3 * F := by
    by_cases h : r / B - l / B ≤ 3 * F
    · exact h
    have p := Int.mul_le_mul_of_nonneg_left
      (show 3 * F + 1 ≤ r / B - l / B by omega) (by omega : 0 ≤ B)
    have eq : B * (3 * F) = 3 * (B * F) := by ac_rfl
    rw [Int.mul_add, eq, Int.mul_one, Int.mul_sub] at p
    have a := Int.ediv_add_emod l B
    have b := Int.ediv_add_emod r B
    have c := Int.emod_nonneg r (by omega : B ≠ 0)
    have f := Int.emod_lt_of_pos l pos
    omega
  unfold check
  rw [← Int.sub_emod]
  exact Int.emod_eq_of_lt (by omega) (by omega)

theorem safe {lo hi l r B F : Int} (pos : 0 < B) (big : 0 < F)
    (old : hi / (B * F) - lo / (B * F) = 2)
    (left : lo ≤ l) (right : r ≤ hi) (ord : l ≤ r)
    (passed : check l r B F = 2) :
    r / B - l / B = 2 ∧ B ≤ r - l - 1 ∧ r - l - 1 ≤ 3 * B - 2 := by
  rw [exactCheck pos big old left right ord] at passed
  have := span pos passed
  exact ⟨passed, by omega, by omega⟩

#print axioms span
#print axioms exactCheck
#print axioms safe

end Bracket

namespace Travel

/- From a zero counter there are n low-group requests and one request to
   the rest for every F increments. The list is in low-to-high order.
   A request charges a full trip to that group even on the way to a
   higher group. Units are slots, before multiplying by a slot cost. -/
def trips (F n : Nat) : List Nat → Nat
  | [] => 0
  | x::xs => n * x + trips F (n / F) xs

def bounds (F b : Nat) : List Nat → Prop
  | [] => True
  | x::xs => x ≤ 3 * b ∧ bounds F (b * F) xs

theorem counter (F n b : Nat) (xs : List Nat) (h : bounds F b xs) :
    trips F n xs ≤ xs.length * (n * (3 * b)) := by
  induction xs generalizing n b with
  | nil => simp [trips]
  | cons x xs ih =>
    obtain ⟨near, far⟩ := h
    have pay : (n / F) * (3 * (b * F)) ≤ n * (3 * b) := by
      calc
        _ = (n / F * F) * (3 * b) := by ac_rfl
        _ ≤ _ := Nat.mul_le_mul_right _ (Nat.div_mul_le_self n F)
    have tail := Nat.le_trans (ih (n / F) _ far) (Nat.mul_le_mul_left _ pay)
    rw [trips, List.length_cons, Nat.add_mul, Nat.one_mul, Nat.add_comm _ (n * (3 * b))]
    exact Nat.add_le_add (Nat.mul_le_mul_left n near) tail

theorem roundBound (D h q n : Nat) (xs : List Nat)
    (range : q ≤ h) (hd : h ≤ D) (cap : n ≤ 2^(h+4*q))
    (dist : bounds (2^q) (2^(D-(h-q))) xs) :
    trips (2^q) n xs ≤ xs.length * (3 * 2^(D+5*q)) := by
  apply Nat.le_trans (counter _ _ _ _ dist)
  apply Nat.mul_le_mul_left
  calc
    _ ≤ 2^(h+4*q) * (3 * 2^(D-(h-q))) := Nat.mul_le_mul_right _ cap
    _ = 3 * (2^(h+4*q) * 2^(D-(h-q))) := by ac_rfl
    _ = _ := by rw [← Nat.pow_add, show h+4*q+(D-(h-q)) = D+5*q by omega]

/- u is the number of prefix bits complete when group scratch was placed.
   h ≤ 2*u + q also covers the first group at u = 0. -/
theorem readBound (D h q u : Nat) (old : u ≤ D) (group : h ≤ 2*u+q) :
    (2 : Nat)^(D-u) * 2^(4*((h+15)/16)+4*q+8) ≤ 2^(D+5*q+12) := by
  rw [← Nat.pow_add]
  apply Nat.pow_le_pow_right (by decide)
  omega

#print axioms counter
#print axioms roundBound
#print axioms readBound

end Travel

namespace Pivots

/- Give each of N independent offers D outcomes, precisely one successful.
   In the application D is twice the number of slots. -/
theorem quiet (D k : Nat) (enough : k ≤ D) :
    (D - k) * D^k ≤ D * (D-1)^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have bound : (D-(k+1)) * D ≤ (D-k) * (D-1) := by
      rw [Nat.mul_sub, Nat.mul_one, Nat.sub_mul, Nat.sub_mul, Nat.succ_mul]
      omega
    rw [Nat.pow_succ, Nat.pow_succ, ← Nat.mul_assoc D _ (D-1)]
    calc
      _ = (D-(k+1)) * D * D^k := by ac_rfl
      _ ≤ ((D-k) * (D-1)) * D^k := Nat.mul_le_mul_right _ bound
      _ = (D-k) * D^k * (D-1) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right _ (ih (by omega))

theorem slot (D k t : Nat) (pos : 0 < D) (few : 2*k ≤ D) :
    (D-1)^k * D^t ≤ D^(k+t) ∧ D^(k+t) ≤ 2 * ((D-1)^k * D^t) := by
  rw [Nat.pow_add]
  constructor
  · exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (Nat.sub_le _ _) k)
  have top := quiet D k (by omega)
  have a := Nat.mul_le_mul_right (D^k) (show D ≤ 2*(D-k) by omega)
  have b : D^k ≤ 2 * (D-1)^k := by
    apply Nat.le_of_mul_le_mul_left _ pos
    calc
      D * D^k ≤ 2*(D-k)*D^k := a
      _ = 2*((D-k)*D^k) := by ac_rfl
      _ ≤ 2*(D*(D-1)^k) := Nat.mul_le_mul_left _ top
      _ = D*(2*(D-1)^k) := by ac_rfl
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ b

/- In either outer section, number pivots by how many slots are
   discarded, from one through the section length. -/
def mass (p : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => mass p n + p (n+1)

def saved (p : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => saved p n + (n+1) * p (n+1)

def Fair (C : Nat) (p : Nat → Nat) (n : Nat) :=
  ∀ i, 0 < i → i ≤ n → p i ≤ C ∧ C ≤ 2 * p i

theorem outer (C : Nat) (p : Nat → Nat) (n : Nat) (h : Fair C p n) :
    mass p n ≤ n*C ∧ n*n*C ≤ 4 * saved p n := by
  induction n with
  | zero => simp [mass, saved]
  | succ n ih =>
    obtain ⟨a,b⟩ := ih fun i pos le => h i pos (by omega)
    obtain ⟨c,d⟩ := h (n+1) (by omega) (by omega)
    rw [mass, saved, Nat.succ_mul n C]
    refine ⟨by omega, ?_⟩
    have e := Nat.mul_le_mul_left (n+1) d
    rw [Nat.mul_left_comm _ 2, Nat.succ_mul n C] at e
    rw [Nat.succ_mul n (n+1), Nat.mul_succ n n, Nat.add_mul, Nat.add_mul, Nat.succ_mul n C]
    omega

theorem squares (a b : Nat) : (a+b)*(a+b) ≤ 2*(a*a+b*b) := by
  have ordered (x y : Nat) (h : x ≤ y) : (x+y)*(x+y) ≤ 2*(x*x+y*y) := by
    obtain ⟨z,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm z x]
    omega
  rcases Nat.le_total a b with h|h
  · exact ordered a b h
  rw [Nat.add_comm a b, Nat.add_comm (a*a)]
  exact ordered b a h

/-- When the excess number of slots is at least B, at least a sixteenth
    of that excess disappears in expectation. The middle contributes no
    savings. Truncating small residual potentials can only help. -/
theorem contraction (u v B C : Nat) (l r mid : Nat → Nat)
    (hl : Fair C l u) (hr : Fair C r v) (hm : Fair C mid B)
    (large : B ≤ u+v) :
    (u+v) * (mass l u + mass r v + mass mid B) ≤ 16 * (saved l u + saved r v) := by
  obtain ⟨a,b⟩ := outer _ _ _ hl
  obtain ⟨c,d⟩ := outer _ _ _ hr
  have e := (outer _ _ _ hm).1
  have f := Nat.mul_le_mul_right C large
  have bound : mass l u + mass r v + mass mid B ≤ 2*((u+v)*C) := by
    rw [Nat.add_mul] at f ⊢
    omega
  calc
    _ ≤ (u+v) * (2*((u+v)*C)) := Nat.mul_le_mul_left _ bound
    _ = 2*(((u+v)*(u+v))*C) := by ac_rfl
    _ ≤ 2*((2*(u*u+v*v))*C) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (squares u v))
    _ = 4*(u*u*C + v*v*C) := by rw [Nat.mul_assoc 2 _ C, Nat.add_mul]; omega
    _ ≤ _ := by omega

#print axioms slot
#print axioms outer
#print axioms contraction

end Pivots
