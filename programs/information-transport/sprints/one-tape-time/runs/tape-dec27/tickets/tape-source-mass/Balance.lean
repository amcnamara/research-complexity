import Trim

/-!
Integer square-root choice of work region width. Keep the consumption
limit k fixed, so the underlying source works simultaneously for all L.
-/
namespace Transport
open Adaptive
variable {N n L k H B e : ℕ}

def scale (N n L k : ℕ) := Nat.sqrt (n * (L+N) * k / N) + 1
def powerLoss (n C : ℕ) := C + (n+1) * (C/(15*n))

theorem scaleFits (hn : 8 ≤ n) (lo : 65536*n ≤ k) (kn : k ≤ N)
    (time : 65536*n*L ≤ N*k) :
    n*(L+N)*k ≤ scale N n L k * scale N n L k * N ∧
    180*scale N n L k ≤ k := by
  have np : 0 < N := by omega
  let v := n*(L+N)*k / N
  have top : n*(L+N)*k < scale N n L k * scale N n L k * N :=
    (Nat.div_lt_iff_lt_mul np).mp (Nat.lt_succ_sqrt v)
  have t : 32768*n*(L+N) ≤ N*k := by
    linarith only [time, Nat.mul_le_mul_left N lo]
  have ub : 32768*v ≤ k*k := by
    apply Nat.le_of_mul_le_mul_right _ np
    have raw : v*N ≤ n*(L+N)*k := Nat.div_mul_le_self _ _
    linarith only [Nat.mul_le_mul_left 32768 raw, Nat.mul_le_mul_right k t]
  have root : 181*v.sqrt ≤ k := by
    apply le_of_not_gt
    intro gt
    have sq := Nat.mul_self_lt_mul_self gt
    linarith only [sq,Nat.mul_le_mul_left 32768 (Nat.sqrt_le v),ub,
      Nat.zero_le (v.sqrt*v.sqrt)]
  refine ⟨top.le,?_⟩
  change 180*(v.sqrt+1) ≤ k
  omega

theorem balance (hn : 8 ≤ n) (lo : 65536*n ≤ k) (kn : k ≤ N)
    (time : 65536*n*L ≤ N*k) :
    loss (L+N) N (11*scale N n L k) k (3*n) (128*n) * k ≤
      54 * scale N n L k * N := by
  obtain ⟨r,small⟩ := scaleFits hn lo kn time
  let e := scale N n L k
  have ep : 0 < e := Nat.succ_pos _
  have kp : 0 < k := by omega
  have np : 0 < N := by omega
  let u := (L+N)/(11*e)
  let v := N/k
  have ru : u*(11*e) ≤ L+N := Nat.div_mul_le_self _ _
  have rv : v*k ≤ N := Nat.div_mul_le_self _ _
  have a : 11*n*u*k ≤ e*N := by
    apply Nat.le_of_mul_le_mul_right _ ep
    change n*(L+N)*k ≤ e*e*N at r
    linarith only [Nat.mul_le_mul_left (n*k) ru,r]
  have b : 180*n*k ≤ e*N := by
    apply Nat.le_of_mul_le_mul_right _ kp
    change n*(L+N)*k ≤ e*e*N at r
    change 180*e ≤ k at small
    linarith only [Nat.mul_le_mul_right (e*N) small, Nat.mul_le_mul_left 180 r,
      Nat.mul_le_mul_left (180*n*k) kn, Nat.zero_le (n*L*k)]
  have b' : 180*n ≤ e := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < N*k by positivity)
    change n*(L+N)*k ≤ e*e*N at r
    change 180*e ≤ k at small
    linarith only [Nat.mul_le_mul_right (e*N) small, Nat.mul_le_mul_left 180 r,
      Nat.zero_le (n*L*k)]
  have g := Nat.mul_le_mul_right (v*k) b'
  have h := Nat.mul_le_mul_left e rv
  change ((6*(3*n)+128*n)+(11*(3*n)+128*n)*(2*(u+v))+(3*n+11*e)*(2*v))*k ≤ 54*e*N
  linarith only [a,b,g,h,Nat.zero_le (e*N)]

theorem priceRate (hn : 8 ≤ n) (kp : 0 < k) (kn : k ≤ N) (small : 180*e ≤ k)
    (cost : B*k ≤ 54*e*N) :
    10*B ≤ 3*N ∧ powerLoss n (allowance N B H k)*k ≤ 83*e*(H+k) := by
  have ub : 10*B ≤ 3*N := by
    apply Nat.le_of_mul_le_mul_right _ kp
    linarith only [cost,Nat.mul_le_mul_right N small]
  refine ⟨ub,?_⟩
  let C := allowance N B H k
  let t := C/(15*n)
  have u : C*(N-B) ≤ B*(H+k) := Nat.div_mul_le_self _ _
  have low : 7*N ≤ 10*(N-B) := by omega
  have size : 7*C*k ≤ 540*e*(H+k) := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < N by omega)
    linarith only [Nat.mul_le_mul_left (C*k) low, Nat.mul_le_mul_right k u,
      Nat.mul_le_mul_right (H+k) cost]
  have dt : t*(15*n) ≤ C := Nat.div_mul_le_self _ _
  have overhead : 40*((n+1)*t) ≤ 3*C := by
    linarith only [dt,Nat.mul_le_mul_right t hn]
  change (C+(n+1)*t)*k ≤ 83*e*(H+k)
  linarith only [size,Nat.mul_le_mul_right k overhead,Nat.zero_le (e*(H+k))]

end Transport
#print axioms Transport.scaleFits
#print axioms Transport.balance
#print axioms Transport.priceRate
