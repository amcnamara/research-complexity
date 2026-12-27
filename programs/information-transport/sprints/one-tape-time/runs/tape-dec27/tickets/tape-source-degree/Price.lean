import RowDensity

/-!
The row count P and independent dimension R need not coincide.
b = n*R/64 is the tape width and u = n*P/2 the consumption cap.
-/
namespace DegreeVolume
open Adaptive Finset
open scoped Classical
noncomputable section

variable {N n P R h u b L : ℕ}

theorem price (wide : 1024 ≤ R) (size : n*P ≤ N) (np : 0 < N)
    (cat : 2*P*h ≤ R*N) (width : 64*b = n*R) (cut : 2*u = P*n)
    (clock : 32768*P*(L+N) ≤ N*R^2) :
    P*(h + loss (L+N) N b u (3*n) n) < R*N := by
  let U := (L+N)/b
  let V := N/u
  have steps : U*b ≤ L+N := Nat.div_mul_le_self _ _
  have visits : V*u ≤ N := Nat.div_mul_le_self _ _
  have travel : 512*n*P*U ≤ R*N := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < R by omega)
    linarith only [Nat.mul_le_mul_left (32768*P) steps,clock,
      congrArg (fun z => z*(512*P*U)) width]
  have consume : n*P*V ≤ 2*N := by
    linarith only [visits,congrArg (fun z => z*V) cut]
  have marks : 64*P*b*V ≤ 2*R*N := by
    linarith only [Nat.mul_le_mul_left R consume,congrArg (fun z => z*(P*V)) width]
  unfold loss
  change P*(h+(6*(3*n)+n+(11*(3*n)+n)*(2*(U+V))+(3*n+b)*(2*V))) < R*N
  linarith only [travel,consume,marks,cat,size,np,Nat.mul_le_mul_right N wide]

theorem fits {Q : Type} [Fintype Q] (states : Fintype.card Q ≤ N)
    (length : N = 2^n) (hn : 0 < n) (size : n*P ≤ N) (cap : R ≤ P)
    (width : 64*b = n*R) (clock : 32768*P*(L+N) ≤ N*R^2)
    (pp : 0 < P) : Width Q (L+N) N b (3*n) := by
  have pn : P ≤ N := (Nat.le_mul_of_pos_left P hn).trans size
  have len : L+N ≤ N*N := by
    apply Nat.le_of_mul_le_mul_left _ pp
    have sq : R^2 ≤ P*N := by rw [sq]; exact Nat.mul_le_mul cap (cap.trans pn)
    linarith only [clock,Nat.mul_le_mul_left N sq,Nat.zero_le (P*(L+N))]
  have bn : b ≤ N := by linarith only [width,size,Nat.mul_le_mul_left n cap]
  have few : 2 ≤ N := by
    rw [length]
    exact Nat.le_self_pow (by omega) _
  have lim : N*N+1 ≤ 2^(3*n) := by
    rw [pow_mul',← length]
    linarith only [Nat.mul_le_mul_left (N*N) few,Nat.mul_le_mul_left N few,few]
  have lm : N+1 ≤ 2^(3*n) :=
    le_trans (Nat.add_le_add_right (Nat.le_mul_of_pos_left N (by omega : 0 < N)) _) lim
  exact ⟨by omega,by omega,lm,by omega,by omega⟩

theorem fastMass {S Q : Type} [Fintype S] [Fintype Q] {M : Machine Q}
    {A : Finset (Word N)} {X : S → Word N}
    (states : Fintype.card Q ≤ N) (length : N = 2^n) (hn : 0 < n)
    (wide : 1024 ≤ R) (size : n*P ≤ N) (cap : R ≤ P)
    (width : 64*b = n*R) (cut : 2*u = P*n)
    (clock : 32768*P*(L+N) ≤ N*R^2)
    (sound : ∀ y, accepts M y → y ∈ A)
    (sp : density X (Fintype.card S) n P R)
    (cat : A.card ≤ 2^h) (small : 2*P*h ≤ R*N) :
    #{s | fast M L (X s)} * N ≤ Fintype.card S := by
  have np : 0 < N := by rw [length]; positivity
  have pp : 0 < P := by omega
  have hb : 0 < b := by
    have := Nat.mul_pos hn (show 0 < R by omega)
    omega
  have hu : 0 < u := by have := Nat.mul_pos pp hn; omega
  have gap := price wide size np small width cut clock
  have space := fits states length hn size cap width clock pp
  have out := rowFraction space hn hb hu cut.le cap sound sp cat gap
  rwa [← length] at out

end
end DegreeVolume
#print axioms DegreeVolume.price
#print axioms DegreeVolume.fits
#print axioms DegreeVolume.fastMass
